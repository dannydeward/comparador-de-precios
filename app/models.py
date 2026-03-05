from app import db, login_manager
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash


# 🔹 Usuario
class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    provincia = db.Column(db.String(100), nullable=False)   # 👈 NUEVO CAMPO

    precios = db.relationship("Precio", backref="usuario", lazy=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# 🔹 Producto (catálogo global)
class Producto(db.Model):
    __tablename__ = "productos"

    id = db.Column(db.Integer, primary_key=True)
    categoria = db.Column(db.String(100), nullable=False)
    nombre = db.Column(db.String(150), nullable=False)

    precios = db.relationship("Precio", backref="producto", lazy=True)


# 🔹 Comercio (catálogo global)
class Comercio(db.Model):
    __tablename__ = "comercios"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(150), nullable=False)

    precios = db.relationship("Precio", backref="comercio", lazy=True)


# 🔹 Precio (histórico por usuario)
class Precio(db.Model):
    __tablename__ = "precios"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    producto_id = db.Column(db.Integer, db.ForeignKey("productos.id"), nullable=False)
    comercio_id = db.Column(db.Integer, db.ForeignKey("comercios.id"), nullable=False)

    mes = db.Column(db.String(7), nullable=False)  # formato YYYY-MM
    precio = db.Column(db.Float, nullable=False)

    __table_args__ = (
        db.UniqueConstraint(
            "user_id", "producto_id", "comercio_id", "mes",
            name="unique_precio_por_mes"
        ),
    )