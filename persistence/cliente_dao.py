from datos.memoria import clientes
import datos.memoria as mem

def listar():
    return clientes

def agregar(nombre, telefono, email):
    cliente = {
        "id": mem.id_cliente,
        "nombre": nombre,
        "telefono": telefono,
        "email": email
    }

    clientes.append(cliente)
    mem.id_cliente += 1

    return cliente

def eliminar(id):
    for c in clientes:
        if c["id"] == id:
            clientes.remove(c)
            return True
    return False

