import sqlite3

from flask import (
    Blueprint,
    flash,
    redirect,
    render_template,
    request,
    url_for,
)

from database.database import conectar_db


categorias_bp = Blueprint(
    "categorias",
    __name__,
    url_prefix="/categorias",
)


@categorias_bp.route("/", methods=["GET", "POST"])
def lista():
    """
    Registra nuevas categorías y muestra las categorías existentes.
    """

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        tipo = request.form.get("tipo", "").strip()
        descripcion = request.form.get("descripcion", "").strip()

        if not nombre:
            flash("El nombre de la categoría es obligatorio.", "error")
            return redirect(url_for("categorias.lista"))

        if tipo not in ("producto", "servicio"):
            flash("Selecciona un tipo de categoría válido.", "error")
            return redirect(url_for("categorias.lista"))

        conexion = conectar_db()

        try:
            conexion.execute(
                """
                INSERT INTO categorias (
                    nombre,
                    tipo,
                    descripcion
                )
                VALUES (?, ?, ?)
                """,
                (
                    nombre,
                    tipo,
                    descripcion or None,
                ),
            )

            conexion.commit()

            flash(
                "La categoría se registró correctamente.",
                "exito",
            )

        except sqlite3.IntegrityError:
            conexion.rollback()

            flash(
                "Ya existe una categoría con ese nombre y tipo.",
                "error",
            )

        except sqlite3.Error as error:
            conexion.rollback()

            print(f"Error al registrar la categoría: {error}")

            flash(
                "No fue posible registrar la categoría.",
                "error",
            )

        finally:
            conexion.close()

        return redirect(url_for("categorias.lista"))

    conexion = conectar_db()

    try:
        categorias = conexion.execute(
            """
            SELECT
                id,
                nombre,
                tipo,
                descripcion,
                activo,
                fecha_registro
            FROM categorias
            ORDER BY id DESC
            """
        ).fetchall()

    finally:
        conexion.close()

    return render_template(
        "categorias/lista.html",
        categorias=categorias,
    )