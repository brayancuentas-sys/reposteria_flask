from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_admin import Admin
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()
admin = Admin(name="Panel Administrador")  # Sin template_mode para evitar errores
login_manager.login_view = "auth.login"
login_manager.login_message = "Por favor inicia sesión para acceder"