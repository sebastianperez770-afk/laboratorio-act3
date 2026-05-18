'''
Ejercicio 4: Sistema de Notificaciones
Define una clase abstracta Notificacion con un método abstracto enviar().
Crea dos clases concretas, Email y SMS, que implementen el método enviar() de manera diferente.
'''

from abc import ABC, abstractmethod

class Notificacion(ABC):
    @abstractmethod
    def enviar(self):
        pass
    
class email(Notificacion):
    def enviar(self):
        return "Mail enviado"
    
class sms(Notificacion):
    def enviar(self):
        return "SMS enviado"