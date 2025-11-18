grammar Spreadsheet;

prog: stat* EOF;

stat: assign | expr;

assign: ID '=' expr;

expr: expr '^' expr                # PowerExpr
    | expr ('*' | '/') expr        # MulDivExpr
    | expr ('+' | '-') expr        # AddSubExpr
    | expr ('=' | '<>' | '<' | '>' | '<=' | '>=') expr # CompareExpr
    | 'NOT' expr                   # NotExpr
    | '(' expr ')'                 # ParenExpr
    | FUNCTION '(' expr (',' expr)* ')' # FuncExpr
    | ID                           # CellRef
    | NUMBER                       # Number
    ;

ID: [A-Z]+[0-9]+;
NUMBER: [0-9]+;
FUNCTION: 'SUM' | 'AVG' | 'IF' | 'FOR';
WS: [ \t\r\n]+ -> skip;
