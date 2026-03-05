from flask import Blueprint, render_template

# 1️⃣ Primero se crea el Blueprint
main_bp = Blueprint("main", __name__)

# 2️⃣ Después se usan los decoradores
@main_bp.route("/")
def index():
    return render_template("index.html")  

