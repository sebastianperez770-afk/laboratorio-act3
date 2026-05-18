'''
Ejercicio 2: Sistema de Pago Define una clase abstracta Pago
con un método abstracto procesar_pago(). Luego, crea dos clases concretas,
TarjetaCredito y PayPal, que implementen el método procesar_pago() de manera diferente.
'''
from abc import ABC, abstractmethod


class Pago(ABC):
    @abstractmethod
    def procesarPago(self):
        pass
    
class tarjetaCredito(Pago):
    def procesarPago(self):
        return "Procesando pago con tarjeta de credito"
    
class paypal(Pago):
    def procesarPago(self):
        return "Procesando pago con paypal"
    
