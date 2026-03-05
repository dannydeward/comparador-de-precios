from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required, current_user
from app import db
from app.models import Producto, Comercio, Precio

dashboard_bp = Blueprint("dashboard", __name__)


# 🔹 Dashboard (GET)
from collections import defaultdict

@dashboard_bp.route("/dashboard", methods=["GET"])
@login_required
def dashboard():

    mes = request.args.get("mes")
    mes2 = request.args.get("mes2")
    comercio_id = request.args.get("comercio")

    productos = Producto.query.all()

    # 🔹 AGRUPAR PRODUCTOS POR CATEGORÍA
    productos_por_categoria = defaultdict(list)
    for producto in productos:
        productos_por_categoria[producto.categoria].append(producto)

    precios_dict = {}
    total_mes = 0
    comparacion = []
    total_mes2 = 0

    if mes and comercio_id:

        # 🔹 PRECIOS MES 1
        precios = Precio.query.filter_by(
            user_id=current_user.id,
            comercio_id=comercio_id,
            mes=mes
        ).all()

        precios_dict = {p.producto_id: p.precio for p in precios}
        total_mes = sum(p.precio for p in precios)

        # 🔵 COMPARACIÓN CON MES 2
        if mes2:

            precios2 = Precio.query.filter_by(
                user_id=current_user.id,
                comercio_id=comercio_id,
                mes=mes2
            ).all()

            precios2_dict = {p.producto_id: p.precio for p in precios2}
            total_mes2 = sum(p.precio for p in precios2)

            for producto in productos:

                precio1 = precios_dict.get(producto.id, 0)
                precio2 = precios2_dict.get(producto.id, 0)

                if precio1 != 0 or precio2 != 0:

                    diferencia = precio1 - precio2

                    if precio2 > 0:
                        porcentaje = (diferencia / precio2) * 100
                    else:
                        porcentaje = 0

                    comparacion.append({
                        "producto": producto.nombre,
                        "precio1": precio1,
                        "precio2": precio2,
                        "diferencia": diferencia,
                        "porcentaje": porcentaje
                    })

    comercios = Comercio.query.all()

    return render_template(
        "dashboard.html",
        mes=mes,
        mes2=mes2,
        comercio=comercio_id,
        productos=productos,
        productos_por_categoria=productos_por_categoria,  # 👈 NUEVO
        comercios=comercios,
        precios_dict=precios_dict,
        total_mes=total_mes,
        comparacion=comparacion,
        total_mes2=total_mes2
    )

# 🔹 Guardar precios (POST)
@dashboard_bp.route("/guardar_precios", methods=["POST"])
@login_required
def guardar_precios():

    mes = request.form.get("mes")
    comercio_id = request.form.get("comercio")

    productos = Producto.query.all()

    for producto in productos:
        campo = f"precio_{producto.id}"
        valor = request.form.get(campo)

        if valor and valor.strip() != "":

            precio_existente = Precio.query.filter_by(
                user_id=current_user.id,
                producto_id=producto.id,
                comercio_id=comercio_id,
                mes=mes
            ).first()

            if precio_existente:
                precio_existente.precio = float(valor)
            else:
                nuevo_precio = Precio(
                    user_id=current_user.id,
                    producto_id=producto.id,
                    comercio_id=comercio_id,
                    mes=mes,
                    precio=float(valor)
                )
                db.session.add(nuevo_precio)

    db.session.commit()

    return redirect(url_for("dashboard.dashboard"))