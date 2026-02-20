from inventario import Inventario
from producto import Producto


def main():
    print("Cargando inventario...")
    inventario = Inventario()

    while True:
        print("\nSistema de Inventarios (con archivos)")
        print("1. Anadir producto")
        print("2. Eliminar producto")
        print("3. Actualizar cantidad")
        print("4. Actualizar precio")
        print("5. Buscar por nombre")
        print("6. Mostrar todos")
        print("7. Salir")

        opcion = input("Elige opcion: ")

        if opcion == "1":
            try:
                id_prod = int(input("ID: "))
                nombre = input("Nombre: ")
                cantidad = int(input("Cantidad: "))
                precio = float(input("Precio: "))
                producto = Producto(id_prod, nombre, cantidad, precio)
                inventario.anadir_producto(producto)
            except ValueError:
                print("Error: ID o cantidad deben ser numeros.")

        elif opcion == "2":
            try:
                id_prod = int(input("ID a eliminar: "))
                inventario.eliminar_producto(id_prod)
            except ValueError:
                print("Error: ID debe ser numero.")

        elif opcion == "3":
            try:
                id_prod = int(input("ID: "))
                cantidad = int(input("Nueva cantidad: "))
                inventario.actualizar_cantidad(id_prod, cantidad)
            except ValueError:
                print("Error: Debe ingresar numeros.")

        elif opcion == "4":
            try:
                id_prod = int(input("ID: "))
                precio = float(input("Nuevo precio: "))
                inventario.actualizar_precio(id_prod, precio)
            except ValueError:
                print("Error: Debe ingresar numeros.")

        elif opcion == "5":
            nombre = input("Nombre a buscar: ")
            inventario.buscar_por_nombre(nombre)

        elif opcion == "6":
            inventario.mostrar_todos()

        elif opcion == "7":
            print("Adios")
            break

        else:
            print("Opcion invalida")


if __name__ == "__main__":
    main()