from datos.vehiculo_dao import VehiculoDAO


class VehiculoService:

    def __init__(self):
        self.dao = VehiculoDAO()

    def listar(self):
        return self.dao.listar()

    def agregar(self, marca, modelo, id_cliente):
        return self.dao.agregar(marca, modelo, id_cliente)

    def eliminar(self, id_vehiculo):
        return self.dao.eliminar(id_vehiculo)

