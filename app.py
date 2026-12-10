
"""Agro Conecta: arquivo principal.

Para rodar, no terminal do VS Code:
    python app.py
e abra http://127.0.0.1:5000 no navegador.
"""

from flask import Flask, render_template

from modulos.agricultores import bp as agricultores_bp
from modulos.prefeitura import bp as prefeitura_bp
from modulos.editais import bp as editais_bp
from modulos.produtos import bp as produtos_bp

app = Flask(__name__)
app.secret_key = "troque-esta-frase"

app.register_blueprint(agricultores_bp)
app.register_blueprint(prefeitura_bp)
app.register_blueprint(editais_bp)
app.register_blueprint(produtos_bp)


@app.route("/")
def inicio():
    return render_template("inicio.html")


if __name__ == "__main__":
    app.run(debug=True)
