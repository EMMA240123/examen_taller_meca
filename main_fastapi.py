from fastapi import FastAPI
from pydantic import BaseModel

from negocio.cliente_service import ClienteService
from negocio.vehiculo_service import VehiculoService
from negocio.servicio_service import ServicioService

app = FastAPI(title="Taller Mecánico API")

cliente_service = ClienteService()
vehiculo_service = VehiculoService()
servicio_service = ServicioService()


# ----------- MODELOS (DOMAIN) -----------

class ClienteIn(BaseModel):
    nombre: str
    email: str
    telefono: str


class VehiculoIn(BaseModel):
    marca: str
    modelo: str
    id_cliente: int


class OrdenIn(BaseModel):
    id_vehiculo: int
    falla: str


# ---------------- CLIENTES ----------------

@app.get("/clientes")
def listar_clientes():
    return cliente_service.listar()


@app.post("/clientes")
def agregar_cliente(cliente: ClienteIn):
    return cliente_service.agregar(
        cliente.nombre,
        cliente.email,
        cliente.telefono
    )


@app.delete("/clientes/{id_cliente}")
def eliminar_cliente(id_cliente: int):
    return cliente_service.eliminar(id_cliente)


# ---------------- VEHICULOS ----------------

@app.get("/vehiculos")
def listar_vehiculos():
    return vehiculo_service.listar()


@app.post("/vehiculos")
def agregar_vehiculo(vehiculo: VehiculoIn):
    return vehiculo_service.agregar(
        vehiculo.marca,
        vehiculo.modelo,
        vehiculo.id_cliente
    )


@app.delete("/vehiculos/{id_vehiculo}")
def eliminar_vehiculo(id_vehiculo: int):
    return vehiculo_service.eliminar(id_vehiculo)


# ---------------- ORDENES ----------------

@app.get("/ordenes")
def listar_ordenes():
    return servicio_service.listar()


@app.post("/ordenes")
def agregar_orden(orden: OrdenIn):
    return servicio_service.agregar(
        orden.id_vehiculo,
        orden.falla
    )


@app.delete("/ordenes/{id_orden}")
def eliminar_orden(id_orden: int):
    return servicio_service.eliminar(id_orden)

