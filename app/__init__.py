from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from config import Config
import os

db = SQLAlchemy()
login_manager = LoginManager()


def create_app():
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)

    # Inicializar extensiones
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"

    # Crear carpeta instance si no existe
    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass 

    # Crear base de datos si no existe
    with app.app_context():
        from app import models
        db.create_all()

    # Registrar blueprints (los vamos a crear después)
    from app.auth import auth_bp
    from app.routes import main_bp
    from app.dashboard import dashboard_bp
    from app.comparaciones import comparaciones_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(comparaciones_bp)

    return app