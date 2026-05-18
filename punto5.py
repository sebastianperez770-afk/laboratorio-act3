'''
Ejercicio 5: Empleados
Crea una clase abstracta Empleado con un método
abstracto calcular_sueldo(). Luego, implementa
dos clases concretas, EmpleadoPorHora y EmpleadoFijo,
que calculen el sueldo de manera diferente.
'''

from abc import ABC, abstractmethod

class Empleado(ABC):
    @abstractmethod
    def calSueldo(self):
        pass
    
class EmpleadoPorHora(Empleado):
    def __init__(self, horasTrabajo, tarifa):
        self._horasTrabajo = horasTrabajo
        self._tarifa = tarifa
        
    def calSueldo(self):
        return self._horasTrabajo * self._tarifa
    
class EmpleadoFijo(Empleado):
    def __init__(self, salario):
        self._salario = salario
        
    def calSueldo(self):
        return self._salario