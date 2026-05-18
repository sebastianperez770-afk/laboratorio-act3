'''
Ejercicio 3: Figuras Geométricas
Crea una clase abstracta Figura con un método abstracto calcular_area().
Luego, implementa dos clases concretas, Circulo y Rectangulo, que calculen el área según su propia lógica.
'''

from abc import ABC, abstractmethod
import math

class Figura(ABC):
    @abstractmethod
    def calArea(self):
        pass
    
class Circulo(Figura):
    def __init__(self, radio):
        self._radio = radio
    
    def calArea(self):
        area = math.pi * self._radio ** 2
        return area
    
class Rectangulo(Figura):
    def __init__(self, base, altura):
        self._base = base
        self._altura = altura
        
    def calArea(self):
        area = self._base * self._altura
        return area