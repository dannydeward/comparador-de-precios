import os

basedir = os.path.abspath(os.path.dirname(__file__))


class Config:
    # 🔐 Clave secreta (sesiones, login, seguridad)
    SECRET_KEY = os.environ.get("SECRET_KEY") or "clave-super-secreta-cambiar-en-produccion"

    # 🗄 Base de datos SQLite dentro de /instance
    SQLALCHEMY_DATABASE_URI = (
        os.environ.get("DATABASE_URL")
        or "sqlite:///" + os.path.join(basedir, "instance", "database.db")
    )

    # ⚙️ Desactiva tracking innecesario (mejora rendimiento)
    SQLALCHEMY_TRACK_MODIFICATIONS = False