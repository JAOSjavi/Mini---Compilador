from compiler.ast_nodes import (
    AdjustAction,
    AndCondition,
    DeviceAction,
    DeviceDecl,
    OrCondition,
    PrintAction,
    Rule,
    SimpleCondition,
    WaitAction,
)
from semantic_analyzer.symbol_table import SymbolTable


class SemanticError(Exception):
    pass


class SemanticAnalyzer:
    def __init__(self):
        self.symbol_table = SymbolTable()
        self.errors: list[str] = []

    def analyze(self, program):
        self.errors = []
        for stmt in program.statements:
            if isinstance(stmt, DeviceDecl):
                self._check_declaration(stmt)
            elif isinstance(stmt, Rule):
                self._check_rule(stmt)
            else:
                self.errors.append(
                    f"Error semántico: sentencia no reconocida '{type(stmt).__name__}'."
                )

        if self.errors:
            raise SemanticError("\n".join(self.errors))

        return self.symbol_table

    # ── Declaraciones ──────────────────────────────────────
    def _check_declaration(self, decl: DeviceDecl):
        try:
            self.symbol_table.declare(decl.name, decl.kind)
        except ValueError as exc:
            self.errors.append(f"Error semántico: {exc}")

    # ── Regla 'cuando' ────────────────────────────────────
    def _check_rule(self, rule: Rule):
        self._check_condition(rule.condition)
        self._check_action_block(rule.actions)

    # ── Condiciones (recursivo para AND/OR) ───────────────
    def _check_condition(self, cond):
        if isinstance(cond, SimpleCondition):
            name = cond.sensor
            if not self.symbol_table.exists(name):
                self.errors.append(
                    f"Error semántico: '{name}' usado en condición sin ser declarado previamente."
                )
            elif self.symbol_table.kind_of(name) != "sensor":
                self.errors.append(
                    f"Error semántico: '{name}' es de tipo "
                    f"'{self.symbol_table.kind_of(name)}', pero las condiciones requieren un sensor."
                )
        elif isinstance(cond, (AndCondition, OrCondition)):
            self._check_condition(cond.left)
            self._check_condition(cond.right)

    # ── Bloque de acciones ────────────────────────────────
    def _check_action_block(self, actions: list):
        """Verifica acciones dentro de un bloque 'cuando'.

        Un 'esperar' reinicia el segmento activo, permitiendo secuencias
        del tipo:  encender X; esperar Ns; apagar X;  (patrón de temporizador).
        """
        # active_segment: acciones por dispositivo desde el último esperar
        active_segment: dict[str, str] = {}

        for action in actions:
            if isinstance(action, WaitAction):
                active_segment.clear()   # nueva fase tras la espera
                continue

            if isinstance(action, PrintAction):
                continue

            if isinstance(action, DeviceAction):
                self._check_device_action(action, active_segment)
            elif isinstance(action, AdjustAction):
                self._check_adjust_action(action)

    def _check_device_action(self, action: DeviceAction, segment: dict):
        target = action.target
        if not self.symbol_table.exists(target):
            self.errors.append(
                f"Error semántico: '{target}' usado en acción sin ser declarado previamente."
            )
            return

        if self.symbol_table.kind_of(target) != "luz":
            self.errors.append(
                f"Error semántico: '{target}' es tipo "
                f"'{self.symbol_table.kind_of(target)}', pero las acciones "
                f"de encendido/apagado requieren una luz."
            )
            return

        prev = segment.get(target)
        if prev is None:
            segment[target] = action.action
            return

        if prev == action.action:
            self.errors.append(
                f"Error semántico: acción duplicada '{action.action} {target};' "
                f"en el mismo segmento del bloque (sin esperar entre medio)."
            )
        else:
            self.errors.append(
                f"Error semántico: conflicto en bloque — '{target}' no puede "
                f"encenderse y apagarse simultáneamente (sin esperar entre medio)."
            )

    def _check_adjust_action(self, action: AdjustAction):
        target = action.target
        if not self.symbol_table.exists(target):
            self.errors.append(
                f"Error semántico: '{target}' usado en 'ajustar' sin ser declarado previamente."
            )
            return

        if self.symbol_table.kind_of(target) != "luz":
            self.errors.append(
                f"Error semántico: '{target}' no es una luz y no puede ajustarse en brillo."
            )
            return

        pct = float(action.percentage)
        if not (0 <= pct <= 100):
            self.errors.append(
                f"Error semántico: el porcentaje '{action.percentage}%' de "
                f"'ajustar {target}' está fuera del rango válido [0, 100]."
            )
