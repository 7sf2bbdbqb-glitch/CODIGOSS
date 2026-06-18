# 1) Animales y sonido:  # Comentario: Encabezado del ejercicio sobre animales y sus sonidos.

# Importamos ABC y abstractmethod para crear clases abstractas  # Comentario: Importa herramientas para definir clases abstractas.
from abc import ABC, abstractmethod  # Comentario: Se importan ABC (clase base abstracta) y abstractmethod (decorador).

# Definimos la clase base abstracta Animal  # Comentario: Declara una clase base que será abstracta.
class Animal(ABC):  # Comentario: Clase Animal hereda de ABC para permitir métodos abstractos.

    # Constructor: inicializa el animal con un nombre  # Comentario: Método especial para inicializar el objeto.
    def __init__(self, nombre):  # Comentario: Recibe el nombre del animal y lo guarda.
        # Guardamos el nombre como atributo de instancia  # Comentario: Asigna el nombre al atributo self.nombre.
        self.nombre = nombre  # Comentario: Guarda el valor de 'nombre' en el objeto actual.

    # Decorador que indica que el siguiente método es abstracto  # Comentario: Marca el método como abstracto.
    @abstractmethod  # Comentario: Obliga a que subclases implementen este método.
    # Método abstracto: obliga a las subclases a implementar este método  # Comentario: Indica que no tiene lógica en la clase base.
    def hacer_sonido(self):  # Comentario: Método que deben implementar los animales específicos.
        pass  # Comentario: No hace nada aquí porque la implementación es abstracta.

# Subclase Perro que hereda de Animal  # Comentario: Declara la clase Perro como heredera de Animal.
class Perro(Animal):  # Comentario: Perro extiende la clase base Animal.
    # Implementación del método hacer_sonido para el Perro  # Comentario: Define cómo suena un perro.
    def hacer_sonido(self):  # Comentario: Implementa el método abstracto para Perro.
        return f"{self.nombre} dice: Guau!"  # Comentario: Devuelve el sonido del perro incluyendo el nombre.

# Subclase Gato que hereda de Animal  # Comentario: Declara la clase Gato como heredera de Animal.
class Gato(Animal):  # Comentario: Gato extiende la clase base Animal.
    # Implementación del método hacer_sonido para el Gato  # Comentario: Define cómo suena un gato.
    def hacer_sonido(self):  # Comentario: Implementa el método abstracto para Gato.
        return f"{self.nombre} dice: Miau!"  # Comentario: Devuelve el sonido del gato incluyendo el nombre.

# Subclase Pajaro que hereda de Animal  # Comentario: Declara la clase Pajaro como heredera de Animal.
class Pajaro(Animal):  # Comentario: Pajaro extiende la clase base Animal.
    # Implementación del método hacer_sonido para el Pajaro  # Comentario: Define cómo suena un pájaro.
    def hacer_sonido(self):  # Comentario: Implementa el método abstracto para Pajaro.
        return f"{self.nombre} dice: Pío pío!"  # Comentario: Devuelve el sonido del pájaro incluyendo el nombre.

# Función que recibe cualquier objeto de tipo Animal  # Comentario: Define una función que trabaja con cualquier Animal.
def reproducir_sonido(animal: Animal):  # Comentario: Parámetro 'animal' es tipado como Animal.
    # Polimorfismo: el mismo método se comporta distinto según la subclase  # Comentario: Explica el comportamiento polimórfico.
    print(animal.hacer_sonido())  # Comentario: Imprime el resultado llamando al método implementado por la subclase.

# Punto de entrada principal del programa  # Comentario: Bloque que se ejecuta solo si corre este archivo directamente.
if __name__ == "__main__":  # Comentario: Verifica si el archivo es el programa principal.
    # Creamos una lista con instancias de diferentes animales  # Comentario: Se crea una lista de objetos Animal.
    animales = [  # Comentario: Asigna una lista a la variable animales.
        Perro("Firulais"),   # Comentario: Crea un Perro con nombre "Firulais".
        Gato("Misu"),        # Comentario: Crea un Gato con nombre "Misu".
        Pajaro("Piolín")     # Comentario: Crea un Pajaro con nombre "Piolín".
    ]  # Comentario: Cierre de la lista.
    
    # Iteramos sobre cada animal de la lista  # Comentario: Bucle para recorrer los animales creados.
    for a in animales:  # Comentario: 'a' toma el valor de cada animal en la lista.
        reproducir_sonido(a)  # Comentario: Llama a la función para imprimir el sonido del animal.