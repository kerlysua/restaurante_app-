"""
Programa principal del sistema Restaurante.

Este módulo permite interactuar con el usuario mediante
un menú de consola para gestionar productos y clientes.
"""

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def mostrar_menu():
    """
    Muestra el menú principal del sistema.
    """

    print("\n================================")
    print("      SISTEMA DE RESTAURANTE")
    print("===============================")
    print("1. Registrar producto")
    print("2. Listar productos")
    print("3. Buscar producto")
    print("--------------------------------")
    print("4. Registrar cliente")
    print("5. Listar clientes")
    print("6. Buscar cliente")
    print("--------------------------------")
    print("7. Salir")


def main():
    restaurante = Restaurante()

    """
    Ejecuta el sistema Restaurante.
    """

    while True:

        mostrar_menu()

        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":
            try:
                nombre = input("Ingrese el nombre del producto: ")
                categoria = input("Ingrese la categoría del producto: ")
                precio = float(input("Ingrese el precio del producto: "))

                disponible = input("¿Disponible? (s/n): ").lower()

                disponible = disponible == "s"

                producto = Producto(nombre, categoria, precio, disponible)
                restaurante.agregar_producto(producto)

                print("\nProducto registrado correctamente.")
            except ValueError as error:
                print(f"\nError: {error}")

        elif opcion == "2":
            restaurante.listar_productos()

        elif opcion == "3":
            nombre = input("Ingrese el nombre del producto a buscar: ")
            producto = restaurante.buscar_producto(nombre)
            if producto:
                print()
                print(producto.mostrar_informacion())
            else:
                print("\nProducto no encontrado.")

        elif opcion == "4":
            id_cliente = int(input("Ingrese el ID del cliente: "))
            nombre = input("Ingrese el nombre del cliente: ")
            correo = input("Ingrese el correo del cliente: ")

            cliente = Cliente(id_cliente, nombre, correo)
            restaurante.agregar_cliente(cliente)

            print("\nCliente registrado correctamente.")

        elif opcion == "5":
            restaurante.listar_clientes()

        elif opcion == "6":
            id_cliente = int(input("Ingrese el ID del cliente a buscar: "))
            cliente = restaurante.buscar_cliente(id_cliente)
            if cliente:
                print()
                print(f"ID: {cliente.id_cliente} | Nombre: {cliente.nombre} | Correo: {cliente.correo}")
            else:
                print("\nCliente no encontrado.")

        elif opcion == "7":
            print("\nGracias por utilizar el sistema Restaurante.")
            break

        else:
            print("\nOpción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()

   