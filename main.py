from flask import Flask, render_template, request, redirect, url_for

from negocio import cliente_service
from negocio import vehiculo_service
from negocio import servicio_service

app = Flask(__name__)


# ======================
# PAGINA PRINCIPAL
# ======================
@app.route("/")
def index():
    return render_template("index.html")


# ======================
# CLIENTES
# ======================
@app.route("/clientes")
def clientes():
    lista = cliente_service.listar()
    return render_template("clientes.html", clientes=lista)


@app.route("/clientes/agregar", methods=["POST"])
def agregar_cliente():
    nombre = request.form["nombre"]
    telefono = request.form["telefono"]
    email = request.form["email"]

    cliente_service.agregar(nombre, telefono, email)

    return redirect(url_for("clientes"))


@app.route("/clientes/eliminar/<int:id>")
def eliminar_cliente(id):
    cliente_service.eliminar(id)
    return redirect(url_for("clientes"))


# ======================
# VEHICULOS
# ======================
@app.route("/vehiculos")
def vehiculos():
    lista = vehiculo_service.listar()
    clientes = cliente_service.listar()

    return render_template(
        "vehiculos.html",
        vehiculos=lista,
        clientes=clientes
    )


@app.route("/vehiculos/agregar", methods=["POST"])
def agregar_vehiculo():
    marca = request.form["marca"]
    modelo = request.form["modelo"]
    cliente_id = int(request.form["cliente_id"])

    vehiculo_service.agregar(marca, modelo, cliente_id)

    return redirect(url_for("vehiculos"))


@app.route("/vehiculos/eliminar/<int:id>")
def eliminar_vehiculo(id):
    vehiculo_service.eliminar(id)
    return redirect(url_for("vehiculos"))


# ======================
# SERVICIOS
# ======================
@app.route("/servicios")
def servicios():
    lista = servicio_service.listar()
    vehiculos = vehiculo_service.listar()

    return render_template(
        "servicios.html",
        servicios=lista,
        vehiculos=vehiculos
    )


@app.route("/servicios/agregar", methods=["POST"])
def agregar_servicio():
    falla = request.form["falla"]
    vehiculo_id = int(request.form["vehiculo_id"])

    servicio_service.agregar(falla, vehiculo_id)

    return redirect(url_for("servicios"))


@app.route("/servicios/eliminar/<int:id>")
def eliminar_servicio(id):
    servicio_service.eliminar(id)
    return redirect(url_for("servicios"))


# ======================
# EJECUTAR
# ======================
if __name__ == "__main__":
    app.run(debug=True)

