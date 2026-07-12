
class Restaurante:

    """
    Clase encargada de administar productos y clientes.
    """

    def __init__(self):
        """
        Inicializa las colecciones del sistema.
        """

        self.productos = []
        self.clientes = []

    # ==================================================
    # Métodos para gestionar productos
    # ==================================================

    def agregar_producto(self, producto):
        """
        Agrega un producto al restaurante.
        """

        self.productos.append(producto)

    def listar_productos(self):
        """Lista todos los productos registrados en el restaurante."""
        if not self.productos:
            print("\nNO EXISTEN PRODUCTOS REGISTRADOS.")
            return
        print("\nLISTA DE PRODUCTOS\n")

        """Buscar un producto por su nombre y devolverlo si existe,
        """"de lo contrario devolver None."""

        for producto in self.productos:
            print(producto.mostrar_informacion())
            print("-" * 40)
    def buscar_producto(self, nombre):

        """Busca un producto por su nommbre """""

        for producto in self.productos:
            if producto.nombre.lower() == nombre.lower():
                return producto
        return None

    # ==================================================
    # Métodos para gestionar clientes
    # ==================================================

    def agregar_cliente(self, cliente):
        """
        Agrega un cliente al restaurante.
        """

        self.clientes.append(cliente)

    def listar_clientes(self):
        """
        Lista todos los clientes registrados.
        """
        if not self.clientes:
            print("\nNO EXISTEN CLIENTES REGISTRADOS.")
            return
    
        print("\nLISTA DE CLIENTES\n")

        for cliente in self.clientes:
            print(f"ID: {cliente.id_cliente} | Nombre: {cliente.nombre} | Correo: {cliente.correo}")
            print("-" * 40)

    def buscar_cliente(self, id_cliente):
        """Busca un cliente por su ID."""
        for cliente in self.clientes:
            if cliente.id_cliente == id_cliente:
                return cliente

        return None    