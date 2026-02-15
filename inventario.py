from producto import Producto

class Inventario:
    def __init__(self):
        self.productos = []

    def añadir_producto(self, producto):
        for p in self.productos:
            if p.get_id() == producto.get_id():
                print("Error: ID ya existe")
                return
        self.productos.append(producto)
        print("Producto añadido")

    def eliminar_producto(self, id):
        for p in self.productos:
            if p.get_id() == id:
                self.productos.remove(p)
                print("Producto eliminado")
                return
        print("Producto no encontrado")

    def actualizar_cantidad(self, id, nueva_cantidad):
        for p in self.productos:
            if p.get_id() == id:
                p.set_cantidad(nueva_cantidad)
                print("Cantidad actualizada")
                return
        print("Producto no encontrado")

    def actualizar_precio(self, id, nuevo_precio):
        for p in self.productos:
            if p.get_id() == id:
                p.set_precio(nuevo_precio)
                print("Precio actualizado")
                return
        print("Producto no encontrado")

    def buscar_por_nombre(self, nombre):
        encontrados = []
        for p in self.productos:
            if nombre.lower() in p.get_nombre().lower():
                encontrados.append(p)
        if encontrados:
            print("Productos encontrados:")
            for p in encontrados:
                print(p)
        else:
            print("No se encontraron productos")

    def mostrar_todos(self):
        if not self.productos:
            print("Inventario vacío")
        else:
            print("Productos:")
            for p in self.productos:
                print(p)