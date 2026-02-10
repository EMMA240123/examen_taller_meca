from datos import cliente_dao

def listar():
    return cliente_dao.listar()

def agregar(nombre, telefono, email):
    return cliente_dao.agregar(nombre, telefono, email)

def eliminar(id):
    return cliente_dao.eliminar(id)

