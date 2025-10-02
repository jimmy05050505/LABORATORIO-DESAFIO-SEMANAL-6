class Vehiculo:
    """
    Clase base que representa un vehículo genérico.
    Contiene atributos y métodos comunes a todos los vehículos.
    """
    
    def __init__(self, marca, modelo, año):
        self.marca = marca
        self.modelo = modelo
        self.año = año
        self.velocidad = 0
        self.encendido = False
    
    def encender(self):
        """Enciende el vehículo"""
        if not self.encendido:
            self.encendido = True
            print(f"{self.marca} {self.modelo} encendido")
        else:
            print("El vehículo ya está encendido")
    
    def apagar(self):
        """Apaga el vehículo"""
        if self.encendido and self.velocidad == 0:
            self.encendido = False
            print(f"{self.marca} {self.modelo} apagado")
        else:
            print("No se puede apagar en movimiento")
    
    def acelerar(self, incremento):
        """Aumenta la velocidad del vehículo"""
        if self.encendido:
            self.velocidad += incremento
            print(f"Velocidad: {self.velocidad} km/h")
        else:
            print("Primero debe encender el vehículo")


class Coche(Vehiculo):
    """
    Clase que hereda de Vehiculo y representa un coche específico.
    Añade características propias de los coches.
    """
    
    def __init__(self, marca, modelo, año, num_puertas, tipo_combustible):
        
        super().__init__(marca, modelo, año)
        self.num_puertas = num_puertas
        self.tipo_combustible = tipo_combustible
        self.marcha_actual = "N"
    
    def cambiar_marcha(self, nueva_marcha):
        """Método específico para coches - cambia la marcha"""
        if self.encendido:
            self.marcha_actual = nueva_marcha
            print(f"Marcha cambiada a: {nueva_marcha}")
        else:
            print("El coche debe estar encendido para cambiar marcha")
    
    def abrir_maletero(self):
        """Método específico para coches - abre el maletero"""
        if not self.encendido:
            print("Maletero abierto")
        else:
            print("Apague el coche para abrir el maletero")


class Motocicleta(Vehiculo):
    """
    Clase que hereda de Vehiculo y representa una motocicleta.
    Añade características específicas de motos.
    """
    
    def __init__(self, marca, modelo, año, tipo_manillar, cilindrada):
        super().__init__(marca, modelo, año)
        self.tipo_manillar = tipo_manillar
        self.cilindrada = cilindrada
        self.estado_caballete = True
    
    def bajar_caballete(self):
        """Método específico para motos - baja el caballete"""
        self.estado_caballete = True
        print("Caballete bajado")
    
    def subir_caballete(self):
        """Método específico para motos - sube el caballete"""
        if self.velocidad == 0:
            self.estado_caballete = False
            print("Caballete subido")
        else:
            print("Detenga la moto para subir el caballete")



if __name__ == "__main__":
    print("=== DEMOSTRACIÓN DE HERENCIA ===")
    
    
    mi_coche = Coche("Toyota", "Corolla", 2022, 4, "Gasolina")
    mi_moto = Motocicleta("Honda", "CBR", 2023, "Deportivo", 600)
    
    
    print("\n--- Probando el coche ---")
    mi_coche.encender()
    mi_coche.acelerar(20)
    mi_coche.cambiar_marcha("2")
    mi_coche.abrir_maletero()
    
    print("\n--- Probando la motocicleta ---")
    mi_moto.encender()
    mi_moto.acelerar(15)
    mi_moto.subir_caballete()
    mi_moto.bajar_caballete()