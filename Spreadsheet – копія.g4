grammar Spreadsheet;

prog: stat* EOF;
stat: assign | expr;
assign: ID '=' expr;

expr: expr '^' expr
    | expr ('*' | '/') expr
    | expr ('+' | '-') expr
    | expr ('=' | '<>' | '<' | '>' | '<=' | '>=') expr
    | 'NOT' expr
    | '(' expr ')'
    | ID
    | NUMBER
    ;

ID: [A-Z]+[0-9]+;
NUMBER: [0-9]+;
WS: [ \t\r\n]+ -> skip;
