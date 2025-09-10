from flask import Flask, render_template, request
import re

app = Flask(__name__)

# Lista de palabras reservadas
reserved_words = {"for", "if", "while", "else", "return"}

@app.route("/", methods=["GET", "POST"])
def index():
    resultado = []
    conteos = {"Palabra Reservada": 0, "Identificador": 0, "Número": 0, "Símbolo": 0, "Total": 0}

    if request.method == "POST":
        texto = request.form.get("codigo", "")

        # Tokenizar (soporta operadores dobles como <=, >=, ++, etc.)
        tokens = re.findall(r"[a-zA-Z_]\w*|\d+(?:\.\d+)?|<=|>=|==|\+\+|--|[^\w\s]", texto)

        for tok in tokens:
            if tok.lower() in reserved_words:
                tipo = "Palabra Reservada"
            elif re.fullmatch(r"[a-zA-Z_]\w*", tok):
                tipo = "Identificador"
            elif re.fullmatch(r"\d+(?:\.\d+)?", tok):
                tipo = "Número"
            elif re.fullmatch(r"[^\w\s]+", tok):
                tipo = "Símbolo"
            else:
                tipo = "Desconocido"

            resultado.append((tok, tipo))
            if tipo in conteos:
                conteos[tipo] += 1
            conteos["Total"] += 1

    return render_template("index.html", resultado=resultado, conteos=conteos)

if __name__ == "__main__":
    app.run(debug=True)
