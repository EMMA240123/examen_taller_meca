from datos.memoria import servicios
import datos.memoria as mem

def listar():
    return servicios

def agregar(falla, vehiculo_id):
    s = {
        "id": mem.id_servicio,
        "falla": falla,
        "vehiculo_id": vehiculo_id
    }

    servicios.append(s)
    mem.id_servicio += 1

    return s

def eliminar(id):
    for s in servicios:
        if s["id"] == id:
            servicios.remove(s)
            return True
    return False

