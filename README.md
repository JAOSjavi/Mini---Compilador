# Mini-compilador: lenguaje de control de iluminacion domotica

Proyecto base para la asignatura de compiladores, implementando:

1. Analisis lexico y sintactico con ANTLR4.
2. Construccion de AST.
3. Analisis semantico (tabla de simbolos y errores).
4. Generacion de IR (TAC simplificado).
5. Traduccion final a script Python ejecutable.

## Estructura

- `main.py`: pipeline completo de compilacion.
- `input.txt`: archivo de entrada por defecto.
- `output_program.py`: salida Python generada.
- `output.txt`: registro de compilacion.
- `gramatica.g4`: gramatica ANTLR4.
- `semantic_analyzer/`: semantica y tabla de simbolos.
- `generated/`: lexer/parser/visitor generados por ANTLR4.
- `codegen/`: IR y generador de Python.
- `tests/`: 10 casos validos y 10 invalidos.
- `run_tests.py`: ejecuta pruebas automatizadas.

## Instalacion

```bash
pip install -r requirements.txt
```

## Generar parser ANTLR

En PowerShell:

```powershell
./scripts/generate_antlr.ps1
```

## Compilar una entrada

```bash
python main.py input.txt
```

## Ejecutar bateria de pruebas

```bash
python run_tests.py
```

## Mermaid sugerido (arquitectura)

```mermaid
flowchart LR
    A[input.txt] --> B[ANTLR Lexer]
    B --> C[ANTLR Parser]
    C --> D[AST Builder]
    D --> E[Semantic Analyzer]
    E --> F[IR Generator]
    F --> G[Python Generator]
    G --> H[output_program.py]
    E --> I[output.txt]
```
