from datos.memoria import vehiculos, vehiculo_id


class VehiculoDAO:

    def listar(self):
        return vehiculos

    def agregar(self, marca, modelo, id_cliente):
        global vehiculo_id

        vehiculo = {
            "id_vehiculo": vehiculo_id,
            "marca": marca,
            "modelo": modelo,
            "id_cliente": id_cliente
        }

        vehiculos.append(vehiculo)
        vehiculo_id += 1

        return vehiculo

    def eliminar(self, id_vehiculo):
        for v in vehiculos:
            if v["id_vehiculo"] == id_vehiculo:
                vehiculos.remove(v)
                return True
        return False

