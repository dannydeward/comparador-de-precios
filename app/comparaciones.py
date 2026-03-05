from flask import Blueprint
from flask_login import login_required

comparaciones_bp = Blueprint("comparaciones", __name__)

@comparaciones_bp.route("/comparaciones")
@login_required
def comparaciones():
    return "Comparaciones funcionando"