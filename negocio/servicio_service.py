from datos.servicio_dao import ServicioDAO


class ServicioService:

    def __init__(self):
        self.dao = ServicioDAO()

    def listar(self):
        return self.dao.listar()

    def agregar(self, id_vehiculo, falla):
        return self.dao.agregar(id_vehiculo, falla)

    def eliminar(self, id_orden):
        return self.dao.eliminar(id_orden)

