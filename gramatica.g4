// ============================================================
// Gramática ANTLR4 — Lenguaje de Control de Iluminación Domótica
// ============================================================
grammar gramatica;

// ─── Regla raíz ─────────────────────────────────────────────
program
    : statement+ EOF
    ;

statement
    : deviceDecl
    | ruleStmt
    ;

// ─── Declaración de dispositivos ────────────────────────────
deviceDecl
    : LUZ    ID SEMI                                   # luzDecl
    | SENSOR ID SEMI                                   # sensorDecl
    | SENSOR ID ASSIGN NUMBER SEMI                     # sensorDeclInit
    ;

// ─── Regla de control ───────────────────────────────────────
ruleStmt
    : CUANDO condition COLON actionBlock               # whenRule
    ;

// ─── Condición (con precedencia: or < and) ──────────────────
condition
    : condition AND condition                          # andCondition
    | condition OR  condition                          # orCondition
    | ID comparator NUMBER                             # simpleCondition
    | '(' condition ')'                                # parenCondition
    ;

// ─── Bloque de acciones ─────────────────────────────────────
actionBlock
    : action+
    ;

// ─── Acciones individuales ──────────────────────────────────
action
    : ENCENDER ID SEMI                                 # encenderAction
    | APAGAR   ID SEMI                                 # apagarAction
    | ESPERAR  NUMBER 's' SEMI                         # esperarAction
    | AJUSTAR  ID A NUMBER PORCENTAJE SEMI             # ajustarAction
    | PRINT '(' STRING ')' SEMI?                       # printAction
    ;

// ─── Comparadores ───────────────────────────────────────────
comparator
    : LT    # ltComp
    | GT    # gtComp
    | EQ    # eqComp
    | LTE   # lteComp
    | GTE   # gteComp
    | NEQ   # neqComp
    ;

// ─── Palabras clave ─────────────────────────────────────────
LUZ        : 'luz' ;
SENSOR     : 'sensor' ;
CUANDO     : 'cuando' ;
ENCENDER   : 'encender' ;
APAGAR     : 'apagar' ;
ESPERAR    : 'esperar' ;
AJUSTAR    : 'ajustar' ;
PRINT      : 'print' ;
A          : 'a' ;
PORCENTAJE : '%' ;
AND        : 'y' ;
OR         : 'o' ;

// ─── Operadores ─────────────────────────────────────────────
LTE    : '<=' ;
GTE    : '>=' ;
NEQ    : '!=' ;
LT     : '<' ;
GT     : '>' ;
EQ     : '==' ;
ASSIGN : '=' ;

// ─── Símbolos ───────────────────────────────────────────────
SEMI  : ';' ;
COLON : ':' ;

// ─── Literales ──────────────────────────────────────────────
NUMBER : [0-9]+ ('.' [0-9]+)? ;
STRING : '"' ~["\r\n]* '"' ;
ID     : [a-zA-Z_][a-zA-Z0-9_]* ;

// ─── Ignorados ──────────────────────────────────────────────
WS            : [ \t\r\n]+   -> skip ;
COMMENT       : '//' ~[\r\n]* -> skip ;
BLOCK_COMMENT : '/*' .*? '*/' -> skip ;
