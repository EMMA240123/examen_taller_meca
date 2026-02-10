from datos import servicio_dao

def listar():
    return servicio_dao.listar()

def agregar(falla, vehiculo_id):
    return servicio_dao.agregar(falla, vehiculo_id)

def eliminar(id):
    return servicio_dao.eliminar(id)

