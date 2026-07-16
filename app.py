from flask import Flask, render_template

from database.database import crear_tablas
from routes.categorias import categorias_bp


app = Flask(__name__)

app.config["SECRET_KEY"] = "studio-g-desarrollo-local"

# Conectar las rutas de categorías con Flask.
app.register_blueprint(categorias_bp)
print(app.url_map)


@app.route("/")
def dashboard():
    """
    Muestra el dashboard principal de Studio G.
    """
    return render_template("dashboard.html")


if __name__ == "__main__":
    crear_tablas()
    app.run(debug=True)