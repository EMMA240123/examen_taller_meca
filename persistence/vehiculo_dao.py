from datos.memoria import vehiculos
import datos.memoria as mem

def listar():
    return vehiculos

def agregar(marca, modelo, cliente_id):
    v = {
        "id": mem.id_vehiculo,
        "marca": marca,
        "modelo": modelo,
        "cliente_id": cliente_id
    }

    vehiculos.append(v)
    mem.id_vehiculo += 1

    return v

def eliminar(id):
    for v in vehiculos:
        if v["id"] == id:
            vehiculos.remove(v)
            return True
    return False

