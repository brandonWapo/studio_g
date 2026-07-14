from flask import Flask, render_template

from database.database import crear_tablas


app = Flask(__name__)


@app.route("/")
def dashboard():
    """
    Muestra el dashboard principal de Studio G.
    """
    return render_template("dashboard.html")


if __name__ == "__main__":
    crear_tablas()

    app.run(debug=True)