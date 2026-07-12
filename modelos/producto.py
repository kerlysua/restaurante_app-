class Producto:
    """"
    Clase que representa un producto del restaurante.
    Utiliza constructor tradicional y decoradores
    @property y @setter para validar los datos.
    """

    def __init__(self, nombre: str, categoria: str, precio: float, disponible: bool = True):
        """
        Inicializacion de los setters para validar los datos al momento de crear el objeto.
        """
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible
#---------Nombre----------
    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, valor):
        if not valor.strip():
            raise ValueError("El nombre no puede estar vacío.")
        self._nombre =valor.strip()
#---------Categoria----------        
    @property
    def categoria(self):
            return self._categoria
    
    @categoria.setter
    def categoria(self, valor):
            if not valor or not valor.strip():
                raise ValueError("La categoría no puede estar vacía.")
            self._categoria = valor.strip()
#---------Precio----------
    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, valor):
        if valor < 0:
            raise ValueError("El precio del producto debe ser mayor que cero.")
        self._precio = valor
#---------Disponible----------
    @property
    def disponible(self):
        return self._disponible

    @disponible.setter
    def disponible(self, valor):
      self._disponible = bool(valor)

    def mostrar_informacion(self):
        """Devuelve la información del producto en un formato legible."""
        estado = "Disponible" if self.disponible else "No disponible"
             
        return(                    
          
            f"Nombre: {self.nombre}\n"
            f"Categoría: {self.categoria}\n"
            f"Precio: ${self.precio:.2f}\n"
            f"Estado: {estado}"
        )


    
