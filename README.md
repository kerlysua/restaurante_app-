# Sistema de Restaurante

## Estudiante

**Nombre:** Kerly Alexandra Suarez Malave

## Descripción del sistema

Este proyecto consiste en un sistema básico de gestión de un restaurante desarrollado en Python utilizando Programación Orientada a Objetos. El sistema permite registrar, listar y buscar productos y clientes mediante un menú interactivo ejecutado desde la consola.

Los objetos se crean dinámicamente a partir de los datos ingresados por el usuario, aplicando los conceptos vistos en la asignatura como constructores, encapsulación, decoradores y clases de datos.

---

## Estructura del proyecto
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
└── main.py
```

- **modelos/**: contiene las clases Producto y Cliente.
- **servicios/**: contiene la clase Restaurante, encargada de administrar los productos y clientes.
- **main.py**: contiene el menú interactivo y permite ejecutar el sistema.

---

## Uso del constructor en la clase Producto

La clase `Producto` utiliza el constructor `__init__()` para crear nuevos objetos con los atributos:
_ Nombre
- Categoría
- Precio
- Disponibilidad

Cada producto se crea con la información ingresada por el usuario mediante el menú interactivo.

---

## Uso de @property y @setter

La clase `Producto` utiliza los decoradores `@property` y `@setter` para controlar el acceso a los atributos y validar la información ingresada.

Las validaciones implementadas son:

- El nombre no puede estar vacío.
- La categoría no puede estar vacía.
- El precio debe ser mayor que cero.

Estas validaciones ayudan a mantener la integridad de los datos registrados.

---

## Uso de @dataclass en la clase Cliente
La clase `Cliente` fue implementada utilizando el decorador `@dataclass`, lo que permite generar automáticamente el constructor y otros métodos especiales, simplificando la creación de objetos.

Los atributos de la clase son:

- id_cliente
- nombre
- correo

---

## Menú interactivo

El sistema presenta un menú con las siguientes opciones:

1. Registrar producto
2. Listar productos
3. Buscar producto
4. Registrar cliente
5. Listar clientes
6. Buscar cliente
7. Salir
El usuario ingresa la información mediante `input()`, se crean los objetos correspondientes y posteriormente se almacenan y consultan desde la clase `Restaurante`.

---

## Reflexión

El desarrollo de esta actividad permitió comprender cómo los datos ingresados por un usuario pueden convertirse en objetos dentro de un programa orientado a objetos. Además, se reforzó el uso de constructores, encapsulación mediante `@property` y `@setter`, el uso de `@dataclass` para simplificar clases y la importancia de organizar el código en una arquitectura modular que facilite su mantenimiento y reutilización.