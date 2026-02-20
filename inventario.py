from producto import Producto

class Inventario:
    def __init__(self, archivo="inventario.txt"):
        self.archivo = archivo
        self.productos = []
        self.cargar_desde_archivo()

    def guardar_en_archivo(self):
        try:
            with open(self.archivo, "w") as f:
                for p in self.productos:
                    f.write(p.to_string() + "\n")
            print("Inventario guardado en archivo.")
        except PermissionError:
            print("Error: No tienes permiso para escribir en el archivo.")
        except Exception as e:
            print("Error al guardar: " + str(e))

    def cargar_desde_archivo(self):
        try:
            with open(self.archivo, "r") as f:
                lineas = f.readlines()
                for linea in lineas:
                    if linea.strip():
                        datos = linea.strip().split(",")
                        if len(datos) == 4:
                            id_prod = int(datos[0])
                            nombre = datos[1]
                            cantidad = int(datos[2])
                            precio = float(datos[3])
                            producto = Producto(id_prod, nombre, cantidad, precio)
                            self.productos.append(producto)
            print("Se cargaron " + str(len(self.productos)) + " productos del archivo.")
        except FileNotFoundError:
            print("Archivo no encontrado. Se creara uno nuevo al guardar.")
        except PermissionError:
            print("Error: No tienes permiso para leer el archivo.")
        except ValueError:
            print("Error: El archivo tiene datos corruptos.")
        except Exception as e:
            print("Error al cargar: " + str(e))

    def anadir_producto(self, producto):
        for p in self.productos:
            if p.get_id() == producto.get_id():
                print("Error: ID ya existe")
                return
        self.productos.append(producto)
        print("Producto anadido")
        self.guardar_en_archivo()

    def eliminar_producto(self, id_prod):
        for p in self.productos:
            if p.get_id() == id_prod:
                self.productos.remove(p)
                print("Producto eliminado")
                self.guardar_en_archivo()
                return
        print("Producto no encontrado")

    def actualizar_cantidad(self, id_prod, nueva_cantidad):
        for p in self.productos:
            if p.get_id() == id_prod:
                p.set_cantidad(nueva_cantidad)
                print("Cantidad actualizada")
                self.guardar_en_archivo()
                return
        print("Producto no encontrado")

    def actualizar_precio(self, id_prod, nuevo_precio):
        for p in self.productos:
            if p.get_id() == id_prod:
                p.set_precio(nuevo_precio)
                print("Precio actualizado")
                self.guardar_en_archivo()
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
            print("Inventario vacio")
        else:
            print("Productos:")
            for p in self.productos:
                print(p)