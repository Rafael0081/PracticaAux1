class Bus:
    def __init__(self, marca: str, capacidad: int = 40, tarifa: float = 1.50):
        self.marca = marca
        self.capacidad = capacidad
        self.pasajeros = 0
        self.tarifa = tarifa
        self.recaudado = 0.0

    def subir_pasajeros(self, n: int) -> int:
        if n < 0:
            raise ValueError("Cantidad negativa no permitida.")
        disponibles = self.capacidad - self.pasajeros
        suben = min(n, disponibles)
        self.pasajeros += suben
        return suben

    def cobrar_pasaje(self) -> float:
        total = self.pasajeros * self.tarifa
        self.recaudado += total
        return total

    def asientos_disponibles(self) -> int:
        return self.capacidad - self.pasajeros

    def __str__(self):
        return (f"Bus {self.marca} - Pasajeros: {self.pasajeros}, "
                f"Asientos libres: {self.asientos_disponibles()}, "
                f"Recaudado: Bs {self.recaudado:.2f}")

# Ejemplo de uso:
if __name__ == "__main__":
    bus = Bus("Toyota", capacidad=30)
    print(bus)
    subieron = bus.subir_pasajeros(12)
    print(f"Subieron {subieron} pasajeros.")
    print(bus)
    cobro = bus.cobrar_pasaje()
    print(f"Total cobrado: Bs {cobro:.2f}")
    print(bus)
