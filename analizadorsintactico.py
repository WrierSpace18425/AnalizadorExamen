import ply.yacc as yacc

# === Definición de tokens (deben coincidir con los que ya genera tu léxico) ===
tokens = (
    "ID", "NUMBER",
    "PLUS", "MINUS", "TIMES", "DIVIDE",
    "EQUALS", "LPAREN", "RPAREN",
    "LBRACE", "RBRACE",
    "SEMICOLON", "LT", "GT", "LE", "GE",
    "FOR", "IF", "ELSE", "WHILE", "RETURN"
)

# === Reglas de la gramática ===

# Un programa es una secuencia de sentencias
def p_program(p):
    """program : program statement
               | statement"""
    pass

# Sentencias
def p_statement(p):
    """statement : assign_statement
                 | expression_statement
                 | if_statement
                 | while_statement
                 | for_statement
                 | return_statement
                 | block"""
    pass

# Asignación
def p_assign_statement(p):
    "assign_statement : ID EQUALS expression SEMICOLON"
    pass

# Expresión sola
def p_expression_statement(p):
    "expression_statement : expression SEMICOLON"
    pass

# Bloques con llaves
def p_block(p):
    "block : LBRACE program RBRACE"
    pass

# If / else
def p_if_statement(p):
    """if_statement : IF LPAREN expression RPAREN statement
                    | IF LPAREN expression RPAREN statement ELSE statement"""
    pass

# While
def p_while_statement(p):
    "while_statement : WHILE LPAREN expression RPAREN statement"
    pass

# For (simplificado)
def p_for_statement(p):
    "for_statement : FOR LPAREN assign_statement expression SEMICOLON expression RPAREN statement"
    pass

# Return
def p_return_statement(p):
    "return_statement : RETURN expression SEMICOLON"
    pass

# Expresiones aritméticas y comparaciones
def p_expression_binop(p):
    """expression : expression PLUS expression
                  | expression MINUS expression
                  | expression TIMES expression
                  | expression DIVIDE expression
                  | expression LT expression
                  | expression GT expression
                  | expression LE expression
                  | expression GE expression"""
    pass

# Agrupación con paréntesis
def p_expression_group(p):
    "expression : LPAREN expression RPAREN"
    pass

# Número
def p_expression_number(p):
    "expression : NUMBER"
    pass

# Identificador
def p_expression_id(p):
    "expression : ID"
    pass

# === Manejo de errores ===
def p_error(p):
    if p:
        print(f"❌ Error de sintaxis en el token: '{p.value}' (línea {getattr(p, 'lineno', '?')})")
    else:
        print("❌ Error de sintaxis: fin inesperado de la entrada")

# === Construcción del parser (se importa desde el léxico) ===
parser = yacc.yacc()
