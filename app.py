
"""Agro Conecta: arquivo principal.

Para rodar, no terminal do VS Code:
    python app.py
e abra http://127.0.0.1:5000 no navegador.
"""

from flask import Flask, render_template

from modulos.prefeitura import bp as prefeitura_bp

app = Flask(__name__)

app.register_blueprint(prefeitura_bp)


@app.route("/")
def inicio():
    return render_template("inicio.html")


if __name__ == "__main__":
    app.run(debug=True)
