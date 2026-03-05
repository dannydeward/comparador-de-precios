from app import create_app, db
from app.models import Producto, Comercio

app = create_app()

with app.app_context():

    # Borra todo antes de volver a cargar
    Producto.query.delete()
    Comercio.query.delete()

    productos = [

# =======================
# ALMACÉN
# =======================

("Almacén", "Arroz tipo parboil"),
("Almacén", "Arroz común"),
("Almacén", "Pasta larga"),
("Almacén", "Pasta corta"),

("Almacén", "Atún desmenuzado en agua"),
("Almacén", "Atún desmenuzado en aceite"),
("Almacén", "Lomitos de atún en agua"),
("Almacén", "Lomitos de atún en aceite"),
("Almacén", "Atún con verduras o mix"),

("Almacén", "Sal"),
("Almacén", "Azúcar"),

("Almacén", "Café torrado 250 gr"),
("Almacén", "Café torrado 500 gr"),
("Almacén", "Café torrado 1000 gr"),
("Almacén", "Café solo tostado 250 gr"),
("Almacén", "Café solo tostado 500 gr"),
("Almacén", "Café solo tostado 1000 gr"),
("Almacén", "Café especialidad 250 gr"),
("Almacén", "Café especialidad 500 gr"),
("Almacén", "Café especialidad 1000 gr"),
("Almacén", "Café instantáneo solo tostado"),
("Almacén", "Café instantáneo especialidad"),
("Almacén", "Cápsulas de café"),

("Almacén", "Harina de trigo 0000"),
("Almacén", "Harina de trigo leudante"),
("Almacén", "Harina de pizza"),
("Almacén", "Harina masa madre"),
("Almacén", "Harina pan integral"),

("Almacén", "Polenta 500 gr"),
("Almacén", "Polenta 1000 gr"),

("Almacén", "Yerba mate 500 gr"),
("Almacén", "Yerba mate 1000 gr"),

("Almacén", "Salsa de tomate 250 gr"),
("Almacén", "Salsa de tomate 500 gr"),
("Almacén", "Salsa de tomate 750 gr"),
("Almacén", "Salsa de tomate 1000 gr"),

("Almacén", "Salsa golf 250 gr"),
("Almacén", "Salsa golf 500 gr"),
("Almacén", "Salsa golf 750 gr"),
("Almacén", "Salsa golf 1000 gr"),

("Almacén", "Mayonesa 250 gr"),
("Almacén", "Mayonesa 500 gr"),
("Almacén", "Mayonesa 750 gr"),
("Almacén", "Mayonesa 1000 gr"),

("Almacén", "Margarina 250 gr"),
("Almacén", "Margarina en barra"),
("Almacén", "Mantequilla 250 gr"),
("Almacén", "Mantequilla en barra"),

("Almacén", "Yogur 250 gr"),

("Almacén", "Aceite de girasol 500 ml"),
("Almacén", "Aceite de girasol 900 ml"),

("Almacén", "Sobre de jugo instantáneo"),

("Almacén", "Gaseosa 2 litros"),
("Almacén", "Gaseosa 1.5 litros"),
("Almacén", "Gaseosa 750 ml"),

("Almacén", "Galletas de agua"),
("Almacén", "Aceitunas"),
("Almacén", "Duraznos en lata"),
("Almacén", "Maíz para cotufas"),

("Almacén", "Papas fritas 450 gr"),
("Almacén", "Papas fritas 750 gr"),
("Almacén", "Papas fritas 1 kg"),

("Almacén", "Paty 2 unidades"),
("Almacén", "Paty 4 unidades"),


# =======================
# VERDURAS
# =======================

("Verduras", "Tomate perita"),
("Verduras", "Tomate redondo"),
("Verduras", "Tomate cherry"),
("Verduras", "Cebolla"),
("Verduras", "Ajo"),
("Verduras", "Papa negra"),
("Verduras", "Papa blanca"),
("Verduras", "Plátano"),
("Verduras", "Pepino"),
("Verduras", "Brócoli"),
("Verduras", "Coliflor"),
("Verduras", "Zanahoria"),
("Verduras", "Calabaza"),
("Verduras", "Cilantro"),
("Verduras", "Perejil"),
("Verduras", "Apio en rama"),
("Verduras", "Acelga"),
("Verduras", "Espinaca"),
("Verduras", "Aguacate / Palta"),


# =======================
# FRUTAS
# =======================

("Frutas", "Manzana"),
("Frutas", "Pera"),
("Frutas", "Banana"),
("Frutas", "Coco"),
("Frutas", "Ananá / Piña"),
("Frutas", "Naranja"),
("Frutas", "Mandarina"),
("Frutas", "Kiwi"),
("Frutas", "Pelón"),
("Frutas", "Durazno"),
("Frutas", "Frutilla / Fresa"),
("Frutas", "Maracuyá / Parchita"),
("Frutas", "Papaya / Lechosa"),
("Frutas", "Sandía / Patilla"),
("Frutas", "Melón"),

# ---------------- CARNES ----------------
    ("Carnes", "Nalga 1 kg"),
    ("Carnes", "Bola de lomo 1 kg"),
    ("Carnes", "Tapa de nalga 1 kg"),
    ("Carnes", "Tapa de asado 1 kg"),
    ("Carnes", "Vacío 1 kg"),
    ("Carnes", "Matambre 1 kg"),
    ("Carnes", "Ojo de bife 1 kg"),
    ("Carnes", "Bife chorizo 1 kg"),
    ("Carnes", "Bife americano 1 kg"),
    ("Carnes", "Carnaza 1 kg"),
    ("Carnes", "Cuadrada 1 kg"),
    ("Carnes", "Peceto 1 kg"),
    ("Carnes", "Tira de asado 1 kg"),
    ("Carnes", "Lomo 1 kg"),
    ("Carnes", "Colita de cuadril 1 kg"),
    ("Carnes", "Pollo entero 1 kg"),
    ("Carnes", "Suprema con piel 1 kg"),
    ("Carnes", "Suprema sin piel 1 kg"),
    ("Carnes", "Pata muslo con piel 1 kg"),
    ("Carnes", "Pata muslo sin piel 1 kg"),
    ("Carnes", "Bondiola 1 kg"),
    ("Carnes", "Lomo de cerdo 1 kg"),
    ("Carnes", "Carre de cerdo 1 kg"),
    ("Carnes", "Chuleta de cerdo 1 kg"),
    ("Carnes", "Chorizo 1 kg"),
    ("Carnes", "Morcilla 1 kg"),

    # ---------------- FIAMBRERÍA ----------------
    ("Fiambrería", "Queso máquina 1 kg"),
    ("Fiambrería", "Queso mozzarella 1 kg"),
    ("Fiambrería", "Queso port salut 1 kg"),
    ("Fiambrería", "Queso cremoso 1 kg"),
    ("Fiambrería", "Jamón cocido 1 kg"),
    ("Fiambrería", "Jamón crudo 1 kg"),
    ("Fiambrería", "Salame 1 kg"),
    ("Fiambrería", "Salchichón 1 kg"),
    ("Fiambrería", "Mortadela 1 kg"),
    ("Fiambrería", "Chorizo colorado 1 kg"),
    ("Fiambrería", "Salchichas 6 unidades"),
    ("Fiambrería", "Salchichas 12 unidades"),
    # ---------------- LIMPIEZA ----------------
    ("Limpieza", "Cloro"),
    ("Limpieza", "Desinfectante"),
    ("Limpieza", "Lavaplatos"),
    ("Limpieza", "Quitagrasa"),
    ("Limpieza", "Limpiabaños"),
    ("Limpieza", "Limpia vidrios"),
    ("Limpieza", "Bolsas de basura"),
    ("Limpieza", "Esponja de alambre"),
    ("Limpieza", "Esponja doble uso"),
    ("Limpieza", "Repasadores"),
    ("Limpieza", "Paños secantes"),
    ("Limpieza", "Toallitas de cocina"),
    ("Limpieza", "Servilletas"),
    ("Limpieza", "Papel aluminio"),
    ("Limpieza", "Jabón en polvo"),
    ("Limpieza", "Suavizante ropa"),
    ("Limpieza", "Barra blanqueadora"),

    # ---------------- HIGIENE PERSONAL ----------------
    ("Higiene personal", "Papel sanitario 30 m"),
    ("Higiene personal", "Papel sanitario 50 m"),
    ("Higiene personal", "Papel sanitario 80 m"),
    ("Higiene personal", "Papel sanitario 100 m"),
    ("Higiene personal", "Desodorante roll-on"),
    ("Higiene personal", "Desodorante en barra"),
    ("Higiene personal", "Crema dental"),
    ("Higiene personal", "Cepillo de dientes"),
    ("Higiene personal", "Afeitadora descartable"),
    ("Higiene personal", "Repuesto de afeitadora"),
    ("Higiene personal", "Espuma de afeitar"),
    ("Higiene personal", "Enjuague bucal"),
    ("Higiene personal", "Toallas sanitarias"),
    ("Higiene personal", "Hilo dental"),
    ("Higiene personal", "Hisopos"),
    ("Higiene personal", "Preservativos"),
    ("Higiene personal", "Talco"),
    ("Higiene personal", "Jabón de baño"),

    # ---------------- GRANJA ----------------
    ("Granja", "Milanesa de pollo 1 kg"),
    ("Granja", "Milanesa de carne 1 kg"),
    ("Granja", "Milanesa de espinaca 1 kg"),
    ("Granja", "Milanesa de pescado 1 kg"),
    ("Granja", "Bastones de pollo 1 kg"),
    ("Granja", "Bastones de pescado 1 kg"),
    ("Granja", "Huevos"),

    # ---------------- PRODUCTOS MASCOTAS ----------------
    ("Productos mascotas", "Piedras para gato 2 kg"),
    ("Productos mascotas", "Piedras para gato 4 kg"),
    ("Productos mascotas", "Comida gato 500 g"),
    ("Productos mascotas", "Comida gato 1 kg"),
    ("Productos mascotas", "Comida perro 500 g"),
    ("Productos mascotas", "Comida perro 1 kg"),
    ("Productos mascotas", "Snack perros"),
    ("Productos mascotas", "Snack gatos"),

    # ---------------- PRODUCTOS VENEZOLANOS ----------------
    ("Productos venezolanos", "Harina de maíz 1 kg"),
    ("Productos venezolanos", "Queso duro 1 kg"),
    ("Productos venezolanos", "Queso semiduro 1 kg"),
    ("Productos venezolanos", "Queso suave 1 kg"),
    ("Productos venezolanos", "Premezcla cachapas 1 kg"),
    ("Productos venezolanos", "Tequeños 12 unidades"),
    ("Productos venezolanos", "Pastelitos 12 unidades"),
    ("Productos venezolanos", "Yuca congelada 1 kg"),
    ("Productos venezolanos", "Chuleta ahumada 1 kg"),
    ("Productos venezolanos", "Plátano maduro 1 kg"),
    ("Productos venezolanos", "Chimó"),
    ("Productos venezolanos", "Té frío 500 g"),
    ("Productos venezolanos", "Té frío 1 kg"),
    ("Productos venezolanos", "Caraotas negras"),
    ("Productos venezolanos", "Arvejas verdes"),
    ("Productos venezolanos", "Lentejas"),
    ("Productos venezolanos", "Panela"),
    ("Productos venezolanos", "Suero"),
    ("Productos venezolanos", "Arepas de trigo"),
    ("Productos venezolanos", "Palmeritas"),
    ("Productos venezolanos", "Salsa de ajo"),
    ("Productos venezolanos", "Chicharrones"),
    ("Productos venezolanos", "Pan andino"),
    ("Productos venezolanos", "Pan de queso"),
    ("Productos venezolanos", "Pan de guayaba"),
    ("Productos venezolanos", "Pan de azúcar"),
    ]

    for categoria, nombre in productos:
        db.session.add(Producto(categoria=categoria, nombre=nombre))


# -------- COMERCIOS --------
    comercios = [
    "Día",
    "Carrefour",
    "COTO",
    "VEA",
    "Jumbo",
    "Disco",
    "Chino del barrio",
    "Panadería del barrio",
    "Carnicería del barrio",
    "Verdulería del barrio",
    "Granja del barrio",
    "Pet shop",
    "Tienda venezolana"
]

    for nombre in comercios:
        db.session.add(Comercio(nombre=nombre))

    db.session.commit()

    print("Datos cargados correctamente")