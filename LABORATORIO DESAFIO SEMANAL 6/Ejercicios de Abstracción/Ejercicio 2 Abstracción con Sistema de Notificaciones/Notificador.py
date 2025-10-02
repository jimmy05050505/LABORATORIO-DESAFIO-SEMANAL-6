from abc import ABC, abstractmethod
from datetime import datetime

class Notificador(ABC):
    """
    Clase abstracta que define el contrato para diferentes tipos de notificadores.
    Establece qué métodos deben implementar todas las notificaciones.
    """
    
    def __init__(self, destinatario):
        self.destinatario = destinatario
        self.fecha_creacion = datetime.now()
    
    @abstractmethod
    def enviar(self, mensaje):
        """Método abstracto para enviar la notificación"""
        pass
    
    @abstractmethod
    def validar_destino(self):
        """Método abstracto para validar el destino"""
        pass
    
    def obtener_info(self):
        """Método concreto que proporciona información común"""
        return f"Notificación para: {self.destinatario} - Creada: {self.fecha_creacion}"


class NotificadorEmail(Notificador):
    """
    Implementación concreta para notificaciones por email.
    Proporciona la lógica específica para emails.
    """
    
    def validar_destino(self):
        """Valida que el destino sea un email válido"""
        return "@" in self.destinatario and "." in self.destinatario
    
    def enviar(self, mensaje):
        """Envía una notificación por email"""
        if self.validar_destino():
            print(f"[EMAIL] Enviando a: {self.destinatario}")
            print(f"Mensaje: {mensaje}")
            print("✅ Email enviado correctamente")
            return True
        else:
            print("❌ Error: Email no válido")
            return False


class NotificadorSMS(Notificador):
    """
    Implementación concreta para notificaciones por SMS.
    Proporciona la lógica específica para SMS.
    """
    
    def validar_destino(self):
        """Valida que el destino sea un número de teléfono válido"""
        
        return (self.destinatario.startswith("+") and 
                len(self.destinatario) > 10 and 
                self.destinatario[1:].isdigit())
    
    def enviar(self, mensaje):
        """Envía una notificación por SMS"""
        if self.validar_destino():
            print(f"[SMS] Enviando a: {self.destinatario}")
            print(f"Mensaje: {mensaje}")
            print("✅ SMS enviado correctamente")
            return True
        else:
            print("❌ Error: Número de teléfono no válido")
            return False


class NotificadorPush(Notificador):
    """
    Implementación concreta para notificaciones push.
    Proporciona la lógica específica para notificaciones push.
    """
    
    def __init__(self, destinatario, dispositivo_id):
        super().__init__(destinatario)
        self.dispositivo_id = dispositivo_id
    
    def validar_destino(self):
        """Valida que el dispositivo ID sea válido"""
        return (isinstance(self.dispositivo_id, str) and 
                len(self.dispositivo_id) == 16)
    
    def enviar(self, mensaje):
        """Envía una notificación push"""
        if self.validar_destino():
            print(f"[PUSH] Enviando a dispositivo: {self.dispositivo_id}")
            print(f"Usuario: {self.destinatario}")
            print(f"Mensaje: {mensaje}")
            print("✅ Notificación push enviada correctamente")
            return True
        else:
            print("❌ Error: ID de dispositivo no válido")
            return False



class SistemaNotificaciones:
    """
    Sistema que utiliza el principio de abstracción para trabajar
    con cualquier tipo de notificador sin conocer los detalles internos.
    """
    
    def __init__(self):
        self.notificadores = []
    
    def agregar_notificador(self, notificador):
        """Agrega un notificador al sistema"""
        self.notificadores.append(notificador)
    
    def enviar_notificacion_masiva(self, mensaje):
        """Envía una notificación a través de todos los notificadores"""
        print(f"\n=== ENVIANDO NOTIFICACIÓN MASIVA ===")
        print(f"Mensaje: '{mensaje}'")
        print("=" * 50)
        
        exitosos = 0
        for notificador in self.notificadores:
            print(f"\nProcesando {notificador.__class__.__name__}:")
            print(notificador.obtener_info())
            if notificador.enviar(mensaje):
                exitosos += 1
        
        print(f"\n📊 Resumen: {exitosos}/{len(self.notificadores)} notificaciones exitosas")



if __name__ == "__main__":
    print("=== SISTEMA DE NOTIFICACIONES CON ABSTRACCIÓN ===")
    
    
    email = NotificadorEmail("usuario@ejemplo.com")
    sms = NotificadorSMS("+1234567890")
    push = NotificadorPush("Juan Pérez", "ABCD1234EFGH5678")
    
    
    sistema = SistemaNotificaciones()
    sistema.agregar_notificador(email)
    sistema.agregar_notificador(sms)
    sistema.agregar_notificador(push)
    
    
    sistema.enviar_notificacion_masiva("¡Recordatorio: Reunión importante a las 15:00!")