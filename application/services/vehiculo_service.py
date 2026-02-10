from datos import vehiculo_dao

def listar():
    return vehiculo_dao.listar()

def agregar(marca, modelo, cliente_id):
    return vehiculo_dao.agregar(marca, modelo, cliente_id)

def eliminar(id):
    return vehiculo_dao.eliminar(id)

