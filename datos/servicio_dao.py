from datos.memoria import ordenes, orden_id


class ServicioDAO:

    def listar(self):
        return ordenes

    def agregar(self, id_vehiculo, falla):
        global orden_id

        orden = {
            "id_orden": orden_id,
            "id_vehiculo": id_vehiculo,
            "falla": falla
        }

        ordenes.append(orden)
        orden_id += 1

        return orden

    def eliminar(self, id_orden):
        for o in ordenes:
            if o["id_orden"] == id_orden:
                ordenes.remove(o)
                return True
        return False

