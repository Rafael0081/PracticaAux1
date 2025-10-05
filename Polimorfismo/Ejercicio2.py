# ejercicio2_videojuego.py
class Videojuego:
    def __init__(self, nombre="Desconocido", plataforma="PC", cantidad_jugadores=0):
        self.nombre = nombre
        self.plataforma = plataforma
        self.cantidad_jugadores = cantidad_jugadores

    # Simulamos sobrecarga de constructor con métodos de clase
    @classmethod
    def from_name_platform(cls, nombre, plataforma):
        return cls(nombre, plataforma, 0)

    @classmethod
    def from_full(cls, nombre, plataforma, cantidad):
        return cls(nombre, plataforma, cantidad)

    # "Sobrecarga" agregarJugadores: por defecto agrega 1; si recibe n, agrega n
    def agregarJugadores(self, n=1):
        """Si n no se da, agrega 1. Si n dado, agrega n."""
        self.cantidad_jugadores += int(n)

    def __str__(self):
        return f"{self.nombre} ({self.plataforma}) - Jugadores: {self.cantidad_jugadores}"

# Ejemplo de uso
if __name__ == "__main__":
    v1 = Videojuego()  # constructor por defecto
    v2 = Videojuego.from_name_platform("AventurasX", "PS5")
    v3 = Videojuego.from_full("MultiWar", "PC", 4)

    v2.agregarJugadores()    # agrega 1
    v3.agregarJugadores(3)   # agrega 3
    print(v1)
    print(v2)
    print(v3)
