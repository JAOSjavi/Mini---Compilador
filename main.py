"""
Mini-Compilador: Lenguaje de Control de Iluminacion Domotica
Punto de entrada principal — ejecuta todas las fases del compilador.
"""
import io
import sys
from pathlib import Path

# Forzar UTF-8 en la consola de Windows para evitar errores de codificacion
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

from antlr4 import CommonTokenStream, FileStream, Token
from antlr4.error.ErrorListener import ErrorListener

from ir.ir_generator import IRGenerator
from codegen.python_generator import PythonGenerator
from compiler.ast_builder import ASTBuilder
from compiler.device_collector import collect_devices
from compiler.ast_nodes import (
    AdjustAction, AndCondition, DeviceAction, DeviceDecl,
    OrCondition, PrintAction, Program, Rule, SimpleCondition, WaitAction,
)
from semantic_analyzer.analyzer import SemanticAnalyzer, SemanticError


PROJECT_ROOT   = Path(__file__).resolve().parent
OUTPUT_PROGRAM = PROJECT_ROOT / "output_program.py"
OUTPUT_LOG     = PROJECT_ROOT / "output.txt"


# ── Formateadores de fases intermedias ───────────────────────
def _build_type_map(lexer_class) -> dict:
    """Construye int → nombre de token desde las constantes de la clase."""
    mapping = {}
    for attr, val in vars(lexer_class).items():
        if isinstance(val, int) and attr.isupper() and not attr.startswith("_"):
            mapping[val] = attr
    # Para tokens anónimos T__N sustituir por su literal (p.ej. '(' ')' 's')
    for tok_type, name in list(mapping.items()):
        if name.startswith("T__") and tok_type < len(lexer_class.literalNames):
            literal = lexer_class.literalNames[tok_type].strip("'")
            mapping[tok_type] = literal
    return mapping


def _extract_tokens(raw_tokens, lexer_class) -> list[tuple]:
    type_map = _build_type_map(lexer_class)
    result = []
    for tok in raw_tokens:
        if tok.type == Token.EOF:
            break
        type_name = type_map.get(tok.type, str(tok.type))
        result.append((type_name, tok.text, tok.line, tok.column))
    return result


def _format_ast(node, indent: int = 0) -> list[str]:
    pad = "  " * indent
    if isinstance(node, Program):
        lines = [f"{pad}Program"]
        for stmt in node.statements:
            lines.extend(_format_ast(stmt, indent + 1))
        return lines
    if isinstance(node, DeviceDecl):
        val = f" = {node.initial_value}" if node.initial_value else ""
        return [f"{pad}DeviceDecl  {node.kind} {node.name}{val}"]
    if isinstance(node, Rule):
        lines = [f"{pad}Rule"]
        lines.append(f"{pad}  condition:")
        lines.extend(_format_ast(node.condition, indent + 2))
        lines.append(f"{pad}  actions:")
        for action in node.actions:
            lines.extend(_format_ast(action, indent + 2))
        return lines
    if isinstance(node, SimpleCondition):
        return [f"{pad}SimpleCondition  {node.sensor} {node.comparator} {node.value}"]
    if isinstance(node, AndCondition):
        lines = [f"{pad}AndCondition"]
        lines.extend(_format_ast(node.left, indent + 1))
        lines.extend(_format_ast(node.right, indent + 1))
        return lines
    if isinstance(node, OrCondition):
        lines = [f"{pad}OrCondition"]
        lines.extend(_format_ast(node.left, indent + 1))
        lines.extend(_format_ast(node.right, indent + 1))
        return lines
    if isinstance(node, DeviceAction):
        return [f"{pad}DeviceAction  {node.action} {node.target}"]
    if isinstance(node, WaitAction):
        return [f"{pad}WaitAction  {node.seconds}s"]
    if isinstance(node, AdjustAction):
        return [f"{pad}AdjustAction  {node.target} a {node.percentage}%"]
    if isinstance(node, PrintAction):
        return [f"{pad}PrintAction  {node.message}"]
    return [f"{pad}{type(node).__name__}"]


# ── Recolector de errores ANTLR4 ─────────────────────────────
class _ErrorCollector(ErrorListener):
    def __init__(self, phase: str):
        super().__init__()
        self.phase  = phase
        self.errors: list[str] = []

    def syntaxError(self, recognizer, offendingSymbol, line, col, msg, e):
        token_text = (
            f" (token: '{offendingSymbol.text}')" if offendingSymbol else ""
        )
        self.errors.append(
            f"[{self.phase}] Linea {line}, columna {col}{token_text}: {msg}"
        )


# ── Pipeline de compilacion ──────────────────────────────────
def _load_antlr():
    try:
        from generated.gramaticaLexer import gramaticaLexer
        from generated.gramaticaParser import gramaticaParser
    except ImportError as exc:
        raise RuntimeError(
            "Archivos ANTLR no encontrados. Ejecuta scripts/generate_antlr.ps1."
        ) from exc
    return gramaticaLexer, gramaticaParser


def compile_source(input_path: Path):
    gramaticaLexer, gramaticaParser = _load_antlr()

    # Fase 1: Analisis Lexico
    stream = FileStream(str(input_path), encoding="utf-8")
    lexer  = gramaticaLexer(stream)

    lex_errors = _ErrorCollector("LEXICO")
    lexer.removeErrorListeners()
    lexer.addErrorListener(lex_errors)

    token_stream = CommonTokenStream(lexer)
    token_stream.fill()
    token_list = _extract_tokens(token_stream.tokens, gramaticaLexer)

    # Fase 2: Analisis Sintactico
    parser = gramaticaParser(token_stream)

    syn_errors = _ErrorCollector("SINTACTICO")
    parser.removeErrorListeners()
    parser.addErrorListener(syn_errors)

    tree = parser.program()

    all_parse_errors = lex_errors.errors + syn_errors.errors
    if all_parse_errors:
        raise ValueError("\n".join(all_parse_errors))

    # Fase 3 (Listener): primer recorrido reactivo — recolecta dispositivos
    declared_devices = collect_devices(tree)

    # Fase 3 (Visitor): construccion del AST
    ast = ASTBuilder().visit(tree)

    # Fase 4: Analisis Semantico
    symbol_table = SemanticAnalyzer().analyze(ast)

    # Fase 5: Generacion de Codigo Intermedio
    ir = IRGenerator().generate(ast)

    # Fase 6: Traduccion a Python
    python_code = PythonGenerator().generate(ir)

    return python_code, ir, symbol_table.all_symbols(), token_list, ast, declared_devices


# ── Utilidades de salida ─────────────────────────────────────
def _write_log(message: str):
    OUTPUT_LOG.write_text(message, encoding="utf-8")


def _build_log(input_file, python_code, ir, symbols, token_list, ast, declared_devices) -> str:
    sep = "=" * 60
    lines = [
        sep,
        "COMPILACION EXITOSA",
        sep,
        f"Entrada : {input_file}",
        f"Salida  : {OUTPUT_PROGRAM}",
        "",
        "-- Fase 1: Analisis Lexico (Tokens) " + "-" * 24,
    ]
    for type_name, text, line, col in token_list:
        lines.append(f"  {type_name:<20}  '{text}'  (linea {line}, col {col})")

    lines += [
        "",
        "-- Fase 2a: Listener — Dispositivos recolectados " + "-" * 11,
    ]
    for kind, name in declared_devices:
        lines.append(f"  enterDecl  {kind:<8}  {name}")

    lines += [
        "",
        "-- Fase 2b: Visitor — Arbol Sintactico Abstracto (AST) " + "-" * 5,
    ]
    lines.extend(_format_ast(ast, indent=1))

    lines += [
        "",
        "-- Fase 3: Analisis Semantico (Tabla de Simbolos) " + "-" * 10,
    ]
    for name, kind in symbols.items():
        lines.append(f"  {name:20s}  {kind}")

    lines += [
        "",
        "-- Codigo Intermedio (IR/TAC) " + "-" * 30,
    ]
    for instr in ir:
        lines.append("  " + repr(instr))

    lines += [
        "",
        "-- Codigo Python Generado " + "-" * 34,
        python_code,
    ]
    return "\n".join(lines)


# ── Punto de entrada ─────────────────────────────────────────
def main():
    input_file = (
        Path(sys.argv[1]) if len(sys.argv) > 1 else PROJECT_ROOT / "input.txt"
    )

    if not input_file.exists():
        msg = f"Error: archivo de entrada '{input_file}' no encontrado."
        _write_log(msg + "\n")
        print(msg)
        sys.exit(1)

    try:
        python_code, ir, symbols, token_list, ast, declared_devices = compile_source(input_file)
        OUTPUT_PROGRAM.write_text(python_code, encoding="utf-8")
        log = _build_log(input_file, python_code, ir, symbols, token_list, ast, declared_devices)
        _write_log(log + "\n")
        print(log)

    except (RuntimeError, ValueError, SemanticError) as exc:
        msg = str(exc)
        _write_log(msg + "\n")
        print(msg)
        sys.exit(1)


if __name__ == "__main__":
    main()
