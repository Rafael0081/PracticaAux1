class Mascota:
    def __init__(self, nombre: str, especie: str, energia: int = 50):
        self.nombre = nombre
        self.especie = especie
        self.energia = max(0, min(100, energia))

    def alimentar(self):
        self.energia = min(100, self.energia + 20)
        return self.energia

    def jugar(self):
        self.energia = max(0, self.energia - 15)
        return self.energia

    def __str__(self):
        return f"{self.nombre} ({self.especie}) - Energía: {self.energia}"

# Ejemplo
if __name__ == "__main__":
    m1 = Mascota("Rex", "Perro", 60)
    m2 = Mascota("Mia", "Gato", 30)
    print(m1)
    m1.alimentar(); print("Después de alimentar:", m1)
    m1.jugar(); print("Después de jugar:", m1)
    print()
    print(m2)
    m2.alimentar(); print("Después de alimentar:", m2)
    m2.jugar(); print("Después de jugar:", m2)
