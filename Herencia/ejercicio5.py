# Ejercicio5.py
class Vehiculo:
    def __init__(self, placa, conductor):
        self.placa = placa
        self.conductor = conductor
    def mostrar(self):
        return f"Placa: {self.placa} - Conductor: {self.conductor}"
    def cambiar_conductor(self, nuevo):
        self.conductor = nuevo

class Auto(Vehiculo): pass
class Moto(Vehiculo): pass
class Camion(Vehiculo): pass

if __name__ == "__main__":
    v1 = Auto("ABC-123", "Carlos")
    v2 = Moto("MOTO-1", "Sofia")
    v3 = Camion("CAM-999", "Pedro")
    for v in (v1, v2, v3):
        print(v.mostrar())
    # cambiar conductor
    v2.cambiar_conductor("Luis")
    print("Después de cambio:", v2.mostrar())
