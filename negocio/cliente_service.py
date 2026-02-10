from datos.cliente_dao import ClienteDAO


class ClienteService:

    def __init__(self):
        self.dao = ClienteDAO()

    def listar(self):
        return self.dao.listar()

    def agregar(self, nombre, email, telefono):
        return self.dao.agregar(nombre, email, telefono)

    def eliminar(self, id_cliente):
        return self.dao.eliminar(id_cliente)

