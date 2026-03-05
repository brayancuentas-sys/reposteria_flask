import pymysql
from flask import Flask
from config import Config

pymysql.install_as_MySQLdb()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Inicializar extensiones
    from .extensions import db, login_manager, admin, migrate
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    admin.init_app(app)
    
    # Registrar blueprints
    from .auth import auth_bp
    app.register_blueprint(auth_bp)
    
    # Configurar admin
    from .admin import configuracion_admin
    configuracion_admin()
    
    return app