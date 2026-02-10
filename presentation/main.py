from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from negocio import cliente_service
from negocio import vehiculo_service
from negocio import servicio_service

app = FastAPI(title="API Taller Mecánico")


# =====================
# MODELOS
# =====================

class Cliente(BaseModel):
    nombre: str
    telefono: str
    email: str


class Vehiculo(BaseModel):
    marca: str
    modelo: str
    cliente_id: int


class Servicio(BaseModel):
    falla: str
    vehiculo_id: int


# =====================
# CLIENTES
# =====================

@app.get("/clientes")
def listar_clientes():
    return cliente_service.listar()


@app.post("/clientes")
def crear_cliente(cliente: Cliente):
    return cliente_service.agregar(
        cliente.nombre,
        cliente.telefono,
        cliente.email
    )


@app.delete("/clientes/{id}")
def eliminar_cliente(id: int):

    ok = cliente_service.eliminar(id)

    if not ok:
        raise HTTPException(status_code=404, detail="No existe")

    return {"mensaje": "Cliente eliminado"}


# =====================
# VEHICULOS
# =====================

@app.get("/vehiculos")
def listar_vehiculos():
    return vehiculo_service.listar()


@app.post("/vehiculos")
def crear_vehiculo(v: Vehiculo):
    return vehiculo_service.agregar(
        v.marca,
        v.modelo,
        v.cliente_id
    )


@app.delete("/vehiculos/{id}")
def eliminar_vehiculo(id: int):

    ok = vehiculo_service.eliminar(id)

    if not ok:
        raise HTTPException(status_code=404, detail="No existe")

    return {"mensaje": "Vehículo eliminado"}


# =====================
# SERVICIOS
# =====================

@app.get("/servicios")
def listar_servicios():
    return servicio_service.listar()


@app.post("/servicios")
def crear_servicio(s: Servicio):
    return servicio_service.agregar(
        s.falla,
        s.vehiculo_id
    )


@app.delete("/servicios/{id}")
def eliminar_servicio(id: int):

    ok = servicio_service.eliminar(id)

    if not ok:
        raise HTTPException(status_code=404, detail="No existe")

    return {"mensaje": "Servicio eliminado"}

