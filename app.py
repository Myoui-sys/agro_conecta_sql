from flask import Flask, render_template

from config import SECRET_KEY
from modulos.prefeitura import bp as prefeituras_bp
from modulos.produtos import bp as produtos_bp

app = Flask(__name__)
app.secret_key = SECRET_KEY

app.register_blueprint(prefeituras_bp)
app.register_blueprint(produtos_bp)


@app.route("/")
def inicio():
    return render_template("inicio.html")


if __name__ == "__main__":
    app.run(debug=True)