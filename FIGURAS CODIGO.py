# 2) Figuras geometricas (área)  # Comentario: Indica el tema del ejercicio: figuras geométricas y su área.

# Importamos ABC y abstractmethod para crear clases abstractas  # Comentario: Importa librerías necesarias para definir clases abstractas.
from abc import ABC, abstractmethod  # Comentario: Importa ABC (base abstracta) y abstractmethod (decorador abstracto).

# Importamos math para usar constantes matemáticas como pi  # Comentario: Importa el módulo math para usar valores como π.
import math  # Comentario: Carga el módulo math.

# Definimos la clase base abstracta Figura  # Comentario: Declara una clase base abstracta para figuras.
class Figura(ABC):  # Comentario: Figura hereda de ABC para permitir métodos abstractos.

    # Decorador que indica que el siguiente método es abstracto  # Comentario: Marca el siguiente método como abstracto.
    @abstractmethod  # Comentario: Indica que este método debe ser implementado en subclases.
    # Método abstracto que obliga a las subclases a calcular el área  # Comentario: Define que las subclases deben implementar el cálculo del área.
    def area(self) -> float:  # Comentario: Firma del método area, devuelve un float.
        pass  # Comentario: No tiene implementación en la clase base.

    # Decorador que indica que el siguiente método es abstracto  # Comentario: Marca el siguiente método como abstracto.
    @abstractmethod  # Comentario: Obliga a las subclases a implementarlo.
    # Método abstracto que obliga a las subclases a implementar el dibujo  # Comentario: Define que las subclases deben implementar el método dibujar.
    def dibujar(self):  # Comentario: Firma del método dibujar para que las figuras se “dibujen”.
        pass  # Comentario: No tiene implementación en la clase base.

# Subclase Circulo que hereda de Figura  # Comentario: Declara la clase Circulo que extiende Figura.
class Circulo(Figura):  # Comentario: Circulo hereda de Figura.

    # Constructor: inicializa el círculo con un radio  # Comentario: Método para crear instancias con un radio.
    def __init__(self, radio: float):  # Comentario: Recibe el radio del círculo.
        self.radio = radio  # Comentario: Guarda el radio como atributo del objeto.

    # Implementación del cálculo del área para el círculo  # Comentario: Implementa el método area específico del círculo.
    def area(self) -> float:  # Comentario: Calcula el área y devuelve un float.
        return math.pi * self.radio ** 2  # Comentario: Fórmula π * r².

    # Implementación del método dibujar para el círculo  # Comentario: Implementa cómo se “dibuja” el círculo (por consola).
    def dibujar(self):  # Comentario: Método que muestra un mensaje del dibujo.
        print(f"Dibujando un círculo de radio {self.radio}")  # Comentario: Imprime un texto con el radio.

# Subclase Rectangulo que hereda de Figura  # Comentario: Declara la clase Rectangulo que extiende Figura.
class Rectangulo(Figura):  # Comentario: Rectangulo hereda de Figura.

    # Constructor: inicializa el rectángulo con ancho y alto  # Comentario: Método para crear instancias con ancho y alto.
    def __init__(self, ancho: float, alto: float):  # Comentario: Recibe ancho y alto del rectángulo.
        self.ancho = ancho  # Comentario: Guarda el ancho como atributo del objeto.
        self.alto = alto    # Comentario: Guarda el alto como atributo del objeto.

    # Implementación del cálculo del área para el rectángulo  # Comentario: Implementa el área del rectángulo.
    def area(self) -> float:  # Comentario: Calcula el área y devuelve un float.
        return self.ancho * self.alto  # Comentario: Fórmula ancho * alto.

    # Implementación del método dibujar para el rectángulo  # Comentario: Implementa cómo se “dibuja” el rectángulo.
    def dibujar(self):  # Comentario: Método que muestra un mensaje del dibujo.
        print(f"Dibujando un rectángulo {self.ancho} x {self.alto}")  # Comentario: Imprime ancho y alto.

# Subclase Triangulo que hereda de Figura  # Comentario: Declara la clase Triangulo que extiende Figura.
class Triangulo(Figura):  # Comentario: Triangulo hereda de Figura.

    # Constructor: inicializa el triángulo con base y altura  # Comentario: Método para crear instancias con base y altura.
    def __init__(self, base: float, altura: float):  # Comentario: Recibe base y altura del triángulo.
        self.base = base      # Comentario: Guarda la base como atributo del objeto.
        self.altura = altura  # Comentario: Guarda la altura como atributo del objeto.

    # Implementación del cálculo del área para el triángulo  # Comentario: Implementa el área del triángulo.
    def area(self) -> float:  # Comentario: Calcula el área y devuelve un float.
        return (self.base * self.altura) / 2  # Comentario: Fórmula (base * altura) / 2.

    # Implementación del método dibujar para el triángulo  # Comentario: Implementa cómo se “dibuja” el triángulo.
    def dibujar(self):  # Comentario: Método que muestra un mensaje del dibujo.
        print(f"Dibujando un triángulo de base {self.base} y altura {self.altura}")  # Comentario: Imprime base y altura.

# Función que recibe cualquier objeto de tipo Figura  # Comentario: Define una función que trabaja con cualquier Figura.
def procesar_figura(figura: Figura):  # Comentario: Parámetro tipado como Figura.
    # Polimorfismo: misma interfaz, distintas implementaciones  # Comentario: Explica el polimorfismo: mismo método, distinto comportamiento.
    figura.dibujar()  # Comentario: Llama al método dibujar según la clase real de la figura.
    print(f"Área = {figura.area():.2f}")  # Comentario: Imprime el área con 2 decimales.

# Punto de entrada principal del programa  # Comentario: Bloque que se ejecuta solo si el archivo es el principal.
if __name__ == "__main__":  # Comentario: Condición estándar de entrada principal.
    # Creamos una lista con instancias de diferentes figuras  # Comentario: Lista de objetos de distintas clases.
    figuras = [  # Comentario: Asigna una lista a la variable figuras.
        Circulo(3),          # Comentario: Crea un Circulo con radio 3.
        Rectangulo(4, 5),    # Comentario: Crea un Rectangulo con ancho 4 y alto 5.
        Triangulo(6, 2)      # Comentario: Crea un Triangulo con base 6 y altura 2.
    ]  # Comentario: Cierre de la lista.

    # Iteramos sobre cada figura de la lista  # Comentario: Recorre la lista para procesar cada figura.
    for f in figuras:  # Comentario: 'f' toma cada figura de la lista.
        procesar_figura(f)   # Comentario: Procesa la figura llamando a la función.
        print("-" * 20)      # Comentario: Imprime una línea separadora de 20 guiones.