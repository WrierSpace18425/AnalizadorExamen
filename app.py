from flask import Flask, render_template, request
import ply.lex as lex

app = Flask(__name__)

# === Palabras reservadas ===
reserved = {
    "for": "FOR",
    "if": "IF",
    "while": "WHILE",
    "else": "ELSE",
    "return": "RETURN"
}

# === Lista de tokens ===
tokens = [
    "ID", "NUMBER",
    "PLUS", "MINUS", "TIMES", "DIVIDE",
    "EQUALS", "LPAREN", "RPAREN",
    "LBRACE", "RBRACE",
    "SEMICOLON", "LT", "GT", "LE", "GE"
] + list(reserved.values())

# === Expresiones regulares de los tokens ===
t_PLUS       = r'\+'
t_MINUS      = r'-'
t_TIMES      = r'\*'
t_DIVIDE     = r'/'
t_EQUALS     = r'='
t_LPAREN     = r'\('
t_RPAREN     = r'\)'
t_LBRACE     = r'\{'
t_RBRACE     = r'\}'
t_SEMICOLON  = r';'
t_LE         = r'<='
t_GE         = r'>='
t_LT         = r'<'
t_GT         = r'>'

def t_NUMBER(t):
    r'\d+'
    t.value = int(t.value)
    return t

def t_ID(t):
    r'[a-zA-Z_]\w*'
    t.type = reserved.get(t.value, "ID")  # revisa si es palabra reservada
    return t

# Ignorar espacios y tabs
t_ignore = " \t"

# Contar saltos de línea
def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

# Manejo de errores
def t_error(t):
    print(f"Caracter ilegal: {t.value[0]}")
    t.lexer.skip(1)

# === Construcción del lexer ===
lexer = lex.lex()

# === Ruta principal con Flask ===
@app.route("/", methods=["GET", "POST"])
def index():
    resultado = []
    conteos = {"Palabra Reservada": 0, "Identificador": 0, "Número": 0, "Símbolo": 0, "Total": 0}

    if request.method == "POST":
        texto = request.form.get("codigo", "")

        lexer.input(texto)

        for tok in lexer:
            if tok.type in reserved.values():
                tipo = "Palabra Reservada"
            elif tok.type == "ID":
                tipo = "Identificador"
            elif tok.type == "NUMBER":
                tipo = "Número"
            else:
                tipo = "Símbolo"

            resultado.append((tok.value, tipo))

            if tipo in conteos:
                conteos[tipo] += 1
            conteos["Total"] += 1

    return render_template("index.html", resultado=resultado, conteos=conteos)

if __name__ == "__main__":
    app.run(debug=True)
