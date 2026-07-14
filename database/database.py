import sqlite3
from pathlib import Path


# Carpeta donde se encuentra este archivo.
CARPETA_DATABASE = Path(__file__).resolve().parent

# Ruta completa del archivo SQLite.
RUTA_DATABASE = CARPETA_DATABASE / "studio_g.db"


def conectar_db():
    """
    Crea y devuelve una conexión con la base de datos SQLite.
    """

    conexion = sqlite3.connect(RUTA_DATABASE)

    # Permite acceder a los resultados usando el nombre de la columna.
    conexion.row_factory = sqlite3.Row

    # Activa las relaciones entre tablas.
    conexion.execute("PRAGMA foreign_keys = ON")

    return conexion


def crear_tablas():
    """
    Crea las tablas iniciales del sistema si todavía no existen.
    """

    conexion = conectar_db()

    try:
        cursor = conexion.cursor()

        cursor.executescript(
            """
            CREATE TABLE IF NOT EXISTS categorias (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                tipo TEXT NOT NULL
                    CHECK (tipo IN ('producto', 'servicio')),
                descripcion TEXT,
                activo INTEGER NOT NULL DEFAULT 1
                    CHECK (activo IN (0, 1)),
                fecha_registro DATETIME NOT NULL
                    DEFAULT CURRENT_TIMESTAMP,

                UNIQUE (nombre, tipo)
            );


            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                codigo TEXT NOT NULL UNIQUE,
                codigo_barras TEXT UNIQUE,
                nombre TEXT NOT NULL,
                descripcion TEXT,

                categoria_id INTEGER NOT NULL,

                precio_compra REAL NOT NULL DEFAULT 0
                    CHECK (precio_compra >= 0),

                precio_venta REAL NOT NULL
                    CHECK (precio_venta >= 0),

                stock INTEGER NOT NULL DEFAULT 0
                    CHECK (stock >= 0),

                stock_minimo INTEGER NOT NULL DEFAULT 0
                    CHECK (stock_minimo >= 0),

                talla TEXT,
                color TEXT,
                marca TEXT,

                activo INTEGER NOT NULL DEFAULT 1
                    CHECK (activo IN (0, 1)),

                fecha_registro DATETIME NOT NULL
                    DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY (categoria_id)
                    REFERENCES categorias(id)
            );


            CREATE TABLE IF NOT EXISTS servicios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                descripcion TEXT,

                categoria_id INTEGER NOT NULL,

                precio_base REAL NOT NULL
                    CHECK (precio_base >= 0),

                duracion_minutos INTEGER NOT NULL DEFAULT 30
                    CHECK (duracion_minutos > 0),

                porcentaje_comision REAL NOT NULL DEFAULT 0
                    CHECK (
                        porcentaje_comision >= 0
                        AND porcentaje_comision <= 100
                    ),

                activo INTEGER NOT NULL DEFAULT 1
                    CHECK (activo IN (0, 1)),

                fecha_registro DATETIME NOT NULL
                    DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY (categoria_id)
                    REFERENCES categorias(id)
            );
            """
        )

        conexion.commit()

        print("Base de datos y tablas creadas correctamente.")

    except sqlite3.Error as error:
        conexion.rollback()
        print(f"Error al crear la base de datos: {error}")

        raise

    finally:
        conexion.close()