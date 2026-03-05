from flask import Blueprint, redirect, url_for, render_template, request, flash
from flask_login import login_required, login_user, logout_user
from .models import User
from .extensions import login_manager

auth_bp = Blueprint("auth", __name__)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@auth_bp.route('/')
def inicio():
    return redirect(url_for('auth.login'))

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == "POST":
        username = request.form.get("nombreusuario")
        password = request.form.get("contrasenia")
        
        usuario = User.query.filter_by(username=username).first()
        
        if usuario and usuario.check_password(password):
            login_user(usuario)
            flash(f"Bienvenido {usuario.username}!", "success")
            return redirect("/admin")
        else:
            flash("Usuario o contraseña incorrectos", "error")
    
    return render_template("login.html")

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash("Sesión cerrada exitosamente", "success")
    return redirect(url_for("auth.login"))