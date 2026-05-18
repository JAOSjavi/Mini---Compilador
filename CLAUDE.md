# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a mini-compiler for a domain-specific language called **"Lenguaje de Control de Iluminación Domótica"** — a home automation lighting control DSL. It is a university compiler design project (Compiladores course). The compiler takes `.txt` source files and outputs executable Python scripts.

## Commands

**Install dependencies:**
```bash
pip install -r requirements.txt
```

**Regenerate ANTLR4 parser files** (required after editing `gramatica.g4`):
```powershell
./scripts/generate_antlr.ps1
```

**Compile a source file:**
```bash
python main.py input.txt
```
Outputs `output_program.py` (compiled Python code) and `output.txt` (compilation log with symbol table, IR, and generated code).

**Run all tests:**
```bash
python run_tests.py
```

## Architecture

The compiler is a classic multi-phase pipeline:

```
Source (.txt) → ANTLR4 Lexer/Parser → AST → Semantic Analysis → IR → Python Output
```

**Phase 1 — Lexing & Parsing (`generated/`, `gramatica.g4`):**  
ANTLR4 generates `gramaticaLexer.py` and `gramaticaParser.py` from the grammar. Never edit files in `generated/` directly — they are overwritten by `generate_antlr.ps1`. All grammar changes go in `gramatica.g4`.

**Phase 2 — AST Construction (`compiler/`):**  
`ast_builder.py` is an ANTLR4 visitor that walks the parse tree and builds typed AST nodes defined in `ast_nodes.py`. Nodes cover device declarations (`DeviceDecl`), conditions (`SimpleCondition`, `AndCondition`, `OrCondition`), actions (`DeviceAction`, `WaitAction`, `AdjustAction`, `PrintAction`), and the top-level `Rule` / `Program`.

**Phase 3 — Semantic Analysis (`semantic_analyzer/`):**  
- `symbol_table.py` tracks declared devices and their kind (`luz` or `sensor`).  
- `analyzer.py` enforces: no redeclarations, type-correct usage (sensors in conditions, lights in actions), no conflicting actions on the same light within a segment, brightness values in 0–100%.  
- The concept of **segments** is key: a `esperar` (wait) action divides a rule body into segments; conflict detection resets per segment.

**Phase 4 — IR Generation (`semantic_analyzer/ir_generator.py`):**  
`IRGenerator` flattens the AST into a tuple-based intermediate representation (TAC-style). Instruction tags: `DECLARE`, `RULE_START`, `RULE_END`, `ACT`, `WAIT`, `ADJUST`, `PRINT`.

**Phase 5 — Code Generation (`codegen/python_generator.py`):**  
`PythonGenerator` translates IR tuples into a Python script. Lights become boolean variables; sensors become numeric variables. Lights with `ajustar` actions also get a `_brillo` companion variable. `esperar` maps to `time.sleep()`.

**Pipeline orchestration (`main.py`):**  
Runs all phases in order, uses a custom `_ErrorCollector` ANTLR listener to surface lexer/parser errors, and writes both output files. Errors at any phase are reported and stop the pipeline.

## DSL Quick Reference

```
luz salon;
sensor temperatura = 20;

cuando temperatura < 18:
    encender salon;
    ajustar salon a 80%;
    esperar 5s;
    apagar salon;
    print("done");
```

- Devices: `luz <id>;` and `sensor <id>;` (with optional `= <value>`)
- Conditions: simple comparisons (`<`, `>`, `==`, `<=`, `>=`, `!=`), compound with `y` (AND) / `o` (OR), groupable with parentheses
- Actions: `encender`, `apagar`, `ajustar … a <N>%`, `esperar <N>s`, `print("<string>")`

## Test Layout

- `tests/valid/valid01.txt` – `valid10.txt`: programs that must compile cleanly.  
- `tests/invalid/invalid01_lexico.txt`, `invalid02-03_sintaxis.txt`, `invalid04-10_semantico.txt`: programs that must produce specific errors (lexical, syntactic, semantic respectively).  
- `run_tests.py` verifies both that valid programs produce no errors and that invalid programs produce the expected error type.
