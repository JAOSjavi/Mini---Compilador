# Documentacion Tecnica — Mini-Compilador de Iluminacion Domotica

**Asignatura:** Compiladores  
**Tema asignado:** Lenguaje de control de iluminacion domotica (Tema 2)  
**Fecha de entrega:** 8 de mayo de 2026

---

## Tabla de Contenido

1. Descripcion General del Proyecto  
2. Diseno del Lenguaje  
3. Gramatica ANTLR4  
4. Fase 1 — Analisis Lexico  
5. Fase 2 — Analisis Sintactico  
6. Fase 3 — Construccion del AST  
7. Fase 4 — Analisis Semantico  
8. Fase 5 — Generacion de Codigo Intermedio (IR/TAC)  
9. Fase 6 — Traduccion a Python  
10. Diagrama Mermaid de Arquitectura  
11. Casos de Prueba Validos (10)  
12. Casos de Prueba Invalidos (10)  
13. Problemas Encontrados y Soluciones  
14. Evidencia de Ejecucion  

---

## 1. Descripcion General del Proyecto

El mini-compilador implementa un lenguaje de dominio especifico (DSL) para controlar la iluminacion de un hogar domotico. El usuario describe dispositivos (luces y sensores) y reglas de control del tipo "cuando el sensor X supera cierto valor, ejecutar una accion sobre la luz Y".

El compilador procesa un archivo fuente `.txt`, valida su estructura lexico-sintactica con ANTLR4, aplica analisis semantico propio en Python y genera un script Python ejecutable que simula el comportamiento del sistema.

### Flujo general

```
Archivo fuente (.txt)
  -> Lexer ANTLR4
  -> Parser ANTLR4
  -> ASTBuilder (Visitor)
  -> SemanticAnalyzer
  -> IRGenerator
  -> PythonGenerator
  -> output_program.py
```

---

## 2. Diseno del Lenguaje

### 2.1 Proposito

Controlar luces del hogar mediante sensores ambientales, usando reglas declarativas simples.

### 2.2 Dispositivos

| Declaracion        | Significado                            |
|--------------------|----------------------------------------|
| `luz <id>;`        | Declara una luz controlable            |
| `sensor <id>;`     | Declara un sensor de lectura numerica  |

### 2.3 Reglas de control

```
cuando <condicion>:
    <accion1>;
    <accion2>;
    ...
```

### 2.4 Condiciones

| Forma                          | Descripcion                          |
|--------------------------------|--------------------------------------|
| `sensor < N`                   | Comparacion simple                   |
| `sensor > N`                   | Comparacion simple                   |
| `sensor == N`                  | Igualdad                             |
| `sensor <= N`                  | Menor o igual                        |
| `sensor >= N`                  | Mayor o igual                        |
| `sensor != N`                  | Distinto de                          |
| `cond1 y cond2`                | Conjuncion (AND logico)              |
| `cond1 o cond2`                | Disyuncion (OR logico)               |
| `(cond)`                       | Agrupacion con parentesis            |

### 2.5 Acciones

| Accion                     | Descripcion                                  |
|----------------------------|----------------------------------------------|
| `encender <luz>;`          | Enciende la luz (estado = True)              |
| `apagar <luz>;`            | Apaga la luz (estado = False)                |
| `esperar <N>s;`            | Pausa de N segundos (time.sleep)             |
| `ajustar <luz> a <N>%;`    | Ajusta el brillo de la luz al N%             |

### 2.6 Comentarios

Se admiten comentarios de linea con `//` y de bloque con `/* ... */`.

### 2.7 Ejemplo completo de programa

```
// Control de sala segun luminosidad ambiental
luz sala;
sensor luz_ambiente;

cuando luz_ambiente < 20:
    encender sala;
    esperar 5s;
    apagar sala;
```

### 2.8 Traduccion esperada a Python

```python
import time

sala = False      # luz: apagada por defecto
luz_ambiente = 0  # sensor: valor inicial

if luz_ambiente < 20:
    sala = True
    time.sleep(5)
    sala = False
```

---

## 3. Gramatica ANTLR4

Archivo: `gramatica.g4`

```antlr
grammar gramatica;

program     : statement+ EOF ;
statement   : deviceDecl | ruleStmt ;

deviceDecl
    : LUZ    ID SEMI    # luzDecl
    | SENSOR ID SEMI    # sensorDecl
    ;

ruleStmt
    : CUANDO condition COLON actionBlock    # whenRule
    ;

condition
    : condition AND condition               # andCondition
    | condition OR  condition               # orCondition
    | ID comparator NUMBER                  # simpleCondition
    | '(' condition ')'                     # parenCondition
    ;

actionBlock : action+ ;

action
    : ENCENDER ID SEMI                      # encenderAction
    | APAGAR   ID SEMI                      # apagarAction
    | ESPERAR  NUMBER 's' SEMI              # esperarAction
    | AJUSTAR  ID A NUMBER PORCENTAJE SEMI  # ajustarAction
    ;

comparator : LT | GT | EQ | LTE | GTE | NEQ ;

// --- Tokens ---
LUZ:'luz'; SENSOR:'sensor'; CUANDO:'cuando';
ENCENDER:'encender'; APAGAR:'apagar'; ESPERAR:'esperar';
AJUSTAR:'ajustar'; A:'a'; PORCENTAJE:'%';
AND:'y'; OR:'o';
LTE:'<='; GTE:'>='; NEQ:'!='; LT:'<'; GT:'>'; EQ:'==';
SEMI:';'; COLON:':';
NUMBER : [0-9]+ ('.' [0-9]+)? ;
ID     : [a-zA-Z_][a-zA-Z0-9_]* ;
WS            : [ \t\r\n]+   -> skip ;
COMMENT       : '//' ~[\r\n]* -> skip ;
BLOCK_COMMENT : '/*' .*? '*/' -> skip ;
```

**Decisiones de diseno:**
- Se usaron *etiquetas* (`# luzDecl`, `# whenRule`, etc.) para que ANTLR4 genere contextos distintos por alternativa, simplificando el Visitor.
- Los operadores `<=`, `>=`, `!=` se declaran ANTES de `<`, `>`, `==` para que el lexer los reconozca correctamente (regla de precedencia lexica por longitud).
- Las condiciones compuestas `y`/`o` son left-recursive; ANTLR4 las resuelve automaticamente.

---

## 4. Fase 1 — Analisis Lexico

**Implementacion:** `generated/gramaticaLexer.py` (generado por ANTLR 4.9.2)

**Responsabilidad:** Convierte el texto fuente en una secuencia de tokens.

**Tokens principales:**

| Token     | Patron                         | Ejemplo     |
|-----------|--------------------------------|-------------|
| LUZ       | `'luz'`                        | `luz`       |
| SENSOR    | `'sensor'`                     | `sensor`    |
| CUANDO    | `'cuando'`                     | `cuando`    |
| ENCENDER  | `'encender'`                   | `encender`  |
| ID        | `[a-zA-Z_][a-zA-Z0-9_]*`      | `sala`      |
| NUMBER    | `[0-9]+ ('.' [0-9]+)?`         | `20`, `5.5` |
| WS        | espacios/tabs/saltos (skip)    | —           |
| COMMENT   | `//` hasta fin de linea (skip) | —           |

**Deteccion de errores lexicos:** se añade un `_ErrorCollector` como listener del lexer (en `main.py`). Cualquier caracter no reconocido genera un error con numero de linea y columna.

**Ejemplo de error lexico:**

Entrada: `sensor @bad;`  
Error: `[LEXICO] Linea 1, columna 7: token recognition error at: '@'`

---

## 5. Fase 2 — Analisis Sintactico

**Implementacion:** `generated/gramaticaParser.py` (generado por ANTLR 4.9.2)

**Responsabilidad:** Verifica que la secuencia de tokens siga la gramatica y construye el arbol de parseo (CST).

**Deteccion de errores sintacticos:** segundo `_ErrorCollector` como listener del parser. Informa token ofensivo, linea y columna.

**Ejemplos de errores sintacticos:**

| Entrada incorrecta                  | Error reportado                                         |
|-------------------------------------|---------------------------------------------------------|
| `luz sala` (falta `;`)              | `missing ';' at 'sensor'`                               |
| `cuando x < 20` (falta `:`)         | `missing ':' at 'encender'`                             |
| `cuando x < 20: prender sala;`      | `mismatched input 'prender' expecting {'encender',...}` |

---

## 6. Fase 3 — Construccion del AST

**Implementacion:** `compiler/ast_builder.py` + `compiler/ast_nodes.py`

**Responsabilidad:** Transforma el CST de ANTLR4 en un AST limpio con nodos Python propios.

**Nodos del AST:**

```python
DeviceDecl(kind, name)          # luz sala  ->  DeviceDecl('luz','sala')
SimpleCondition(sensor, op, value)
AndCondition(left, right)
OrCondition(left, right)
DeviceAction(action, target)    # encender sala -> DeviceAction('encender','sala')
WaitAction(seconds)
AdjustAction(target, percentage)
Rule(condition, actions)
Program(statements)
```

**Patron de diseno:** Visitor (extiende `ParseTreeVisitor` de ANTLR4). Cada tipo de contexto del parser tiene su metodo `visitXxx` correspondiente en `ASTBuilder`.

---

## 7. Fase 4 — Analisis Semantico

**Implementacion:** `semantic_analyzer/analyzer.py` + `semantic_analyzer/symbol_table.py`

**Responsabilidad:** Validar reglas semanticas sobre el AST ya construido.

### Tabla de simbolos

La clase `SymbolTable` mantiene un diccionario `nombre -> tipo` (`"luz"` o `"sensor"`). Las operaciones son:
- `declare(name, kind)` — registra un dispositivo; lanza `ValueError` si ya existe.
- `exists(name)` — comprueba si el nombre fue declarado.
- `kind_of(name)` — devuelve el tipo del dispositivo.

### Reglas validadas

| Regla                                     | Error generado                                                  |
|-------------------------------------------|-----------------------------------------------------------------|
| Dispositivo no declarado en condicion     | `'X' usado en condicion sin ser declarado previamente`         |
| Tipo incorrecto en condicion (luz!=sensor)| `'X' es de tipo 'luz', pero las condiciones requieren un sensor`|
| Dispositivo no declarado en accion        | `'X' usado en accion sin ser declarado previamente`            |
| Tipo incorrecto en accion (sensor!=luz)   | `'X' es tipo 'sensor', pero las acciones requieren una luz`    |
| Conflicto encender/apagar sin esperar     | `'X' no puede encenderse y apagarse simultaneamente`           |
| Accion duplicada en mismo segmento        | `accion duplicada 'encender X;' en el mismo segmento`          |
| Redeclaracion de dispositivo              | `'X' ya fue declarado previamente como luz`                    |
| Porcentaje fuera de [0, 100]              | `el porcentaje '120%' esta fuera del rango valido [0, 100]`    |

### Deteccion de conflictos y duplicados

El analizador procesa el bloque de acciones por *segmentos*: cada vez que aparece un `esperar` se reinicia el rastreo por dispositivo. Esto permite el patron de temporizador valido:

```
encender sala;   <- primer segmento: encender
esperar 5s;      <- reset de segmento
apagar sala;     <- segundo segmento: apagar  (VALIDO)
```

Pero detecta:

```
encender sala;   <- primer segmento
apagar sala;     <- mismo segmento -> CONFLICTO
```

---

## 8. Fase 5 — Generacion de Codigo Intermedio (IR/TAC)

**Implementacion:** `codegen/ir_generator.py`

**Responsabilidad:** Recorre el AST y produce una lista de instrucciones de codigo intermedio (representadas como tuplas Python — forma simplificada de TAC/Three-Address Code).

### Instrucciones IR

| Instruccion                         | Significado                                   |
|-------------------------------------|-----------------------------------------------|
| `('DECLARE', 'luz', 'sala')`        | Declaracion de luz                            |
| `('DECLARE', 'sensor', 'lux')`      | Declaracion de sensor                         |
| `('RULE_START', 'lux < 20')`        | Inicio de bloque condicional (expr Python)    |
| `('ACT', 'encender', 'sala')`       | Accion sobre dispositivo                      |
| `('WAIT', '5')`                     | Pausa de 5 segundos                           |
| `('ADJUST', 'sala', '75')`          | Ajuste de brillo al 75%                       |
| `('RULE_END',)`                     | Fin del bloque condicional                    |

### Traduccion de condiciones a expresion Python

| Condicion en fuente              | Expresion en IR                                   |
|----------------------------------|---------------------------------------------------|
| `x < 20`                         | `'x < 20'`                                        |
| `x < 20 y y > 5`                 | `'(x < 20) and (y > 5)'`                          |
| `x < 5 o x > 90`                 | `'(x < 5) or (x > 90)'`                           |

---

## 9. Fase 6 — Traduccion a Python

**Implementacion:** `codegen/python_generator.py`

**Responsabilidad:** Convierte la lista IR en codigo Python ejecutable (string).

### Reglas de traduccion

| IR                               | Python generado                          |
|----------------------------------|------------------------------------------|
| `DECLARE luz sala`               | `sala = False  # luz: apagada por defecto` |
| `DECLARE sensor lux`             | `lux = 0  # sensor: valor inicial`       |
| `RULE_START 'lux < 20'`          | `if lux < 20:`                           |
| `ACT encender sala`              | `    sala = True`                        |
| `ACT apagar sala`                | `    sala = False`                       |
| `WAIT 5`                         | `    time.sleep(5)`                      |
| `ADJUST lampara 40`              | `    lampara_brillo = 40`                |

Si se usa `esperar`, se añade automaticamente `import time` al inicio del archivo.

---

## 10. Diagrama Mermaid de Arquitectura

```mermaid
flowchart TD
    A["input.txt\n(Codigo fuente)"] --> B["ANTLR4 Lexer\ngramaticaLexer.py"]
    B -->|"Tokens"| C["ANTLR4 Parser\ngramaticaParser.py"]
    C -->|"CST"| D["ASTBuilder\ncompiler/ast_builder.py"]

    B -->|"Error lexico"| ERR["Reporte de error\nFase + Linea + Columna"]
    C -->|"Error sintactico"| ERR

    D -->|"AST"| E["SemanticAnalyzer\nsemantic_analyzer/analyzer.py"]
    E -->|"SymbolTable"| F["IRGenerator\ncodegen/ir_generator.py"]
    E -->|"Error semantico"| ERR

    F -->|"IR/TAC"| G["PythonGenerator\ncodegen/python_generator.py"]
    G -->|"Script Python"| H["output_program.py"]

    E & F & G --> LOG["output.txt\n(log de compilacion)"]

    style ERR fill:#f96,color:#000
    style H fill:#9f6,color:#000
    style LOG fill:#6af,color:#000
```

---

## 11. Casos de Prueba Validos (10)

Todos los casos estan en `tests/valid/` y compilan exitosamente con `python main.py`.

| Test   | Archivo                | Caracteristica demostrada                          |
|--------|------------------------|----------------------------------------------------|
| v-01   | `valid01.txt`          | Regla basica: encender con condicion `<`           |
| v-02   | `valid02.txt`          | Temporizador: encender, esperar, (sin apagar)      |
| v-03   | `valid03.txt`          | Apagar con condicion `>`                           |
| v-04   | `valid04.txt`          | Condicion `==`, secuencia encender+esperar         |
| v-05   | `valid05.txt`          | Multiples luces encendidas en un mismo bloque      |
| v-06   | `valid06.txt`          | Comparador `<=` (menor o igual)                    |
| v-07   | `valid07.txt`          | Comparador `>=` (mayor o igual)                    |
| v-08   | `valid08.txt`          | Comparador `!=`, patron temporizador encender/apagar|
| v-09   | `valid09.txt`          | Condicion compuesta `y` (AND logico)               |
| v-10   | `valid10.txt`          | Condicion `o` (OR logico) + accion `ajustar`       |

**Ejemplo v-10 (caracteristicas avanzadas):**

Entrada:
```
luz lampara;
sensor hora;
cuando hora < 8 o hora >= 22:
    encender lampara;
    ajustar lampara a 40%;
```

Python generado:
```python
lampara = False      # luz: apagada por defecto
lampara_brillo = 100 # brillo inicial al 100%
hora = 0             # sensor: valor inicial

if (hora < 8) or (hora >= 22):
    lampara = True
    lampara_brillo = 40
```

---

## 12. Casos de Prueba Invalidos (10)

Todos los casos estan en `tests/invalid/` y el compilador reporta el error correspondiente.

| Test  | Archivo                                    | Tipo de error | Descripcion                                    |
|-------|--------------------------------------------|---------------|------------------------------------------------|
| i-01  | `invalid01_lexico.txt`                     | LEXICO        | Caracter `@` no valido en identificador        |
| i-02  | `invalid02_sintaxis.txt`                   | SINTACTICO    | Falta `;` al declarar luz                      |
| i-03  | `invalid03_sintaxis.txt`                   | SINTACTICO    | Falta `:` despues de la condicion              |
| i-04  | `invalid04_semantico_sensor_no_declarado.txt` | SEMANTICO  | Sensor `ambiente` no declarado                 |
| i-05  | `invalid05_semantico_luz_no_declarada.txt` | SEMANTICO     | Luz `sala` usada en accion sin declarar        |
| i-06  | `invalid06_semantico_conflicto.txt`        | SEMANTICO     | `encender` y `apagar` la misma luz sin esperar |
| i-07  | `invalid07_semantico_duplicada.txt`        | SEMANTICO     | `encender sala` dos veces en el mismo segmento |
| i-08  | `invalid08_semantico_tipo.txt`             | SEMANTICO     | `ambiente` es luz pero se usa como sensor      |
| i-09  | `invalid09_semantico_redeclaracion.txt`    | SEMANTICO     | `sala` declarada dos veces                     |
| i-10  | `invalid10_sintaxis_accion.txt`            | SINTACTICO    | Accion `prender` no existe en el lenguaje      |

**Ejemplo de salida de error (i-06):**
```
Error semantico: conflicto en bloque — 'sala' no puede
encenderse y apagarse simultaneamente (sin esperar entre medio).
```

---

## 13. Problemas Encontrados y Soluciones

| Problema                                              | Solucion aplicada                                                    |
|-------------------------------------------------------|----------------------------------------------------------------------|
| ANTLR4 runtime 4.13.2 incompatible con JAR 4.9.2     | Instalacion de `antlr4-python3-runtime==4.9.2` para igualar versiones|
| Salida en consola Windows con error de codificacion  | Redefinicion de `sys.stdout` con `io.TextIOWrapper(encoding="utf-8")`|
| Patron temporizador `enc; esperar; apag;` marcado como conflicto | Reinicio del segmento activo al encontrar `WaitAction`  |
| Gramatica `rule` renombrada a `ruleStmt` tras extension | ASTBuilder reescrito con metodos `visitWhenRule`, `visitLuzDecl`, etc.|
| Condiciones AND/OR requieren recursividad            | ANTLR4 las resuelve con left-recursion; visitor con `condition(0/1)` |
| `'s'` en `esperar Ns;` sin token nombrado            | Token implicito `T__2` generado por ANTLR; sin impacto en el visitor  |

---

## 14. Evidencia de Ejecucion

### Compilacion exitosa de input.txt

```
python main.py input.txt
```

Salida en consola:
```
============================================================
COMPILACION EXITOSA
============================================================
Entrada : input.txt
Salida  : .../output_program.py

-- Tabla de Simbolos ---------------------------------------
  sala                  luz
  luz_ambiente          sensor

-- Codigo Intermedio (IR/TAC) ------------------------------
  ('DECLARE', 'luz', 'sala')
  ('DECLARE', 'sensor', 'luz_ambiente')
  ('RULE_START', 'luz_ambiente < 20')
  ('ACT', 'encender', 'sala')
  ('WAIT', '5')
  ('ACT', 'apagar', 'sala')
  ('RULE_END',)

-- Codigo Python Generado ----------------------------------
import time

sala = False      # luz: apagada por defecto
luz_ambiente = 0  # sensor: valor inicial

if luz_ambiente < 20:
    sala = True
    time.sleep(5)
    sala = False
```

### Bateria automatizada de pruebas

```
python run_tests.py
```

Resultado esperado:
```
== VALIDOS  (deben compilar sin error) ==
  [OK] valid01.txt
  [OK] valid02.txt
  ... (10/10)

== INVALIDOS (deben detectar error) ==
  [OK] invalid01_lexico.txt
  ... (10/10)

Resultado: 20/20 correctos
TODO CORRECTO
```
