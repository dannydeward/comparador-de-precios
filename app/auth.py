from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_user, logout_user, login_required
from app.models import User
from app import db

auth_bp = Blueprint("auth", __name__)

#aqui creamos la funcion login 

@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email")
        password = request.form.get("password")

        user = User.query.filter_by(email=email).first()

        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for("dashboard.dashboard"))

        else:
            flash("Email o contraseña incorrectos", "danger")

    return render_template("login.html")

#aqui creamos la funcion registro

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        email = request.form.get("email")
        password = request.form.get("password")
        provincia = request.form.get("provincia")

        # Verificar si ya existe
        existing_user = User.query.filter(
            (User.username == username) | (User.email == email)
        ).first()

        if existing_user:
            flash("Usuario o email ya existe")
            return redirect(url_for("auth.register"))

        # Crear usuario
        new_user = User(
            username=username,
            email=email,
            provincia=provincia
        )

        new_user.set_password(password)

        db.session.add(new_user)
        db.session.commit()

        flash("Usuario creado correctamente")
        return redirect(url_for("auth.login"))

    return render_template("register.html") 


@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("auth.login"))