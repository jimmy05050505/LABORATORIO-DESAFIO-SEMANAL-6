from abc import ABC, abstractmethod
import math

class FiguraGeometrica(ABC):
    """
    Clase abstracta que define la interfaz para figuras geométricas.
    No se puede instanciar directamente - debe ser heredada.
    """
    
    @abstractmethod
    def area(self):
        """Método abstracto que debe ser implementado por las subclases"""
        pass
    
    @abstractmethod
    def perimetro(self):
        """Método abstracto que debe ser implementado por las subclases"""
        pass
    
    def descripcion(self):
        """Método concreto que puede ser usado por todas las subclases"""
        return f"Esta figura tiene área: {self.area():.2f} y perímetro: {self.perimetro():.2f}"


class Circulo(FiguraGeometrica):
    """
    Implementación concreta de FiguraGeometrica para círculos.
    Debe implementar todos los métodos abstractos.
    """
    
    def __init__(self, radio):
        self.radio = radio
    
    def area(self):
        """Calcula el área del círculo: π * r²"""
        return math.pi * self.radio ** 2
    
    def perimetro(self):
        """Calcula el perímetro del círculo: 2 * π * r"""
        return 2 * math.pi * self.radio


class Rectangulo(FiguraGeometrica):
    """
    Implementación concreta de FiguraGeometrica para rectángulos.
    Debe implementar todos los métodos abstractos.
    """
    
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
    
    def area(self):
        """Calcula el área del rectángulo: base * altura"""
        return self.base * self.altura
    
    def perimetro(self):
        """Calcula el perímetro del rectángulo: 2*(base + altura)"""
        return 2 * (self.base + self.altura)


class Triangulo(FiguraGeometrica):
    """
    Implementación concreta de FiguraGeometrica para triángulos.
    Debe implementar todos los métodos abstractos.
    """
    
    def __init__(self, lado1, lado2, lado3):
        self.lado1 = lado1
        self.lado2 = lado2
        self.lado3 = lado3
    
    def area(self):
        """Calcula el área usando la fórmula de Herón"""
        s = self.perimetro() / 2
        return math.sqrt(s * (s - self.lado1) * (s - self.lado2) * (s - self.lado3))
    
    def perimetro(self):
        """Calcula el perímetro del triángulo: suma de sus lados"""
        return self.lado1 + self.lado2 + self.lado3



if __name__ == "__main__":
    print("=== ABSTRACCIÓN CON FIGURAS GEOMÉTRICAS ===")
    
    
    circulo = Circulo(5)
    rectangulo = Rectangulo(4, 6)
    triangulo = Triangulo(3, 4, 5)
    
    
    figuras = [circulo, rectangulo, triangulo]
    
    for figura in figuras:
        print(f"\n{figura.__class__.__name__}:")
        print(figura.descripcion())