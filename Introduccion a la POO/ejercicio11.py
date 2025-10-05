class ProductoSimple:
    def __init__(self, nombre: str, precio: float):
        self._nombre = nombre
        self._precio = precio

    # getters / setters
    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, val):
        self._nombre = val

    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, val):
        if val < 0:
            raise ValueError("Precio no puede ser negativo.")
        self._precio = val

    def __del__(self):
        # usado solo como ejemplo; en Python no es determinista
        # se muestra para cumplir el enunciado
        # print(f"Producto {self._nombre} destruido")
        pass

    def __str__(self):
        return f"{self._nombre} - Bs {self._precio:.2f}"


class Pedido:
    _next_id = 1

    def __init__(self, productos=None):
        self.id_pedido = Pedido._next_id
        Pedido._next_id += 1
        self.productos = productos[:] if productos else []
        self.estado = "registrado"

    def add_producto(self, producto: ProductoSimple, cantidad: int = 1):
        self.productos.append((producto, cantidad))

    def total(self) -> float:
        return sum(p.precio * c for p, c in self.productos)

    def __del__ (self):
        pass

    def __str__(self):
        lines = [f"Pedido #{self.id_pedido} - Estado: {self.estado}"]
        for p, c in self.productos:
            lines.append(f"  {p.nombre} x{c} = Bs {p.precio*c:.2f}")
        lines.append(f"Total: Bs {self.total():.2f}")
        return "\n".join(lines)

# Ejemplo
if __name__ == "__main__":
    prod1 = ProductoSimple("Cafe", 8.0)
    prod2 = ProductoSimple("Pastel", 12.5)
    pedido = Pedido()
    pedido.add_producto(prod1, 2)
    pedido.add_producto(prod2, 1)
    print(prod1)
    print(pedido)
