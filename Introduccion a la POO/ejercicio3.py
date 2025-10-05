class Producto:
    def __init__(self, nombre: str, precio: float, stock: int):
        self.nombre = nombre
        self.precio = precio
        self.stock = max(0, stock)

    def vender(self, cantidad: int) -> bool:
        if cantidad <= 0:
            raise ValueError("Cantidad a vender debe ser > 0")
        if cantidad > self.stock:
            return False
        self.stock -= cantidad
        return True

    def reabastecer(self, cantidad: int) -> None:
        if cantidad <= 0:
            raise ValueError("Cantidad a reabastecer debe ser > 0")
        self.stock += cantidad

    def __str__(self):
        return f"{self.nombre} - Precio: Bs {self.precio:.2f}, Stock: {self.stock}"

# Ejemplo
if __name__ == "__main__":
    p = Producto("Jugo", 5.0, 10)
    print(p)
    vendido = p.vender(3)
    print("Venta exitosa?" , vendido, p)
    p.reabastecer(5)
    print("Después de reabastecer:", p)
