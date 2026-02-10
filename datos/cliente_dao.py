from datos.memoria import clientes, cliente_id


class ClienteDAO:

    def listar(self):
        return clientes

    def agregar(self, nombre, email, telefono):
        global cliente_id

        cliente = {
            "id_cliente": cliente_id,
            "nombre": nombre,
            "email": email,
            "telefono": telefono
        }

        clientes.append(cliente)
        cliente_id += 1

        return cliente

    def eliminar(self, id_cliente):
        for c in clientes:
            if c["id_cliente"] == id_cliente:
                clientes.remove(c)
                return True
        return False

