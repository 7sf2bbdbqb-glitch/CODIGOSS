# 3) Vehículos y movimientos:  # Comentario: Indica el tema del ejercicio sobre vehículos y su movimiento.

# Importamos ABC y abstractmethod para crear clases abstractas  # Comentario: Importa herramientas para definir clases abstractas.
from abc import ABC, abstractmethod  # Comentario: Importa ABC (clase base abstracta) y abstractmethod (decorador abstracto).

# Definimos la clase base abstracta Vehiculo  # Comentario: Declara una clase base abstracta para vehículos.
class Vehiculo(ABC):  # Comentario: Vehiculo hereda de ABC para usar métodos abstractos.

    # Constructor: inicializa el vehículo con una marca  # Comentario: Método que inicializa el objeto con una marca.
    def __init__(self, marca: str):  # Comentario: Recibe marca como parámetro con tipo str.
        self.marca = marca  # Comentario: Guarda la marca como atributo del objeto.

    # Decorador que indica que el siguiente método es abstracto  # Comentario: Marca el siguiente método como abstracto.
    @abstractmethod  # Comentario: Obliga a las subclases a implementar el método.
    # Método abstracto que obliga a las subclases a implementar arrancar  # Comentario: Define que arrancar debe implementarse en subclases.
    def arrancar(self):  # Comentario: Método abstracto para arrancar un vehículo.
        pass  # Comentario: No tiene implementación en la clase base.

    # Decorador que indica que el siguiente método es abstracto  # Comentario: Marca el siguiente método como abstracto.
    @abstractmethod  # Comentario: Obliga a las subclases a implementar el método.
    # Método abstracto que obliga a las subclases a implementar moverse  # Comentario: Define que moverse debe implementarse en subclases.
    def moverse(self):  # Comentario: Método abstracto para moverse un vehículo.
        pass  # Comentario: No tiene implementación en la clase base.

# Subclase Auto que hereda de Vehiculo  # Comentario: Declara la clase Auto como subclase de Vehiculo.
class Auto(Vehiculo):  # Comentario: Auto hereda de Vehiculo.

    # Implementación del método arrancar para el Auto  # Comentario: Implementa el comportamiento de arrancar para Auto.
    def arrancar(self):  # Comentario: Método que arranca el auto.
        print(f"Auto {self.marca} arrancando con llave.")  # Comentario: Muestra un mensaje indicando cómo arranca el auto.

    # Implementación del método moverse para el Auto  #