# ejercicio3_matriz.py
class Matriz:
    def __init__(self, datos=None, size=10):
        self.size = size
        if datos is None:
            # matriz identidad
            self.m = [[1.0 if i == j else 0.0 for j in range(size)] for i in range(size)]
        else:
            # aceptar lista de listas (validar dimensiones)
            if len(datos) != size or any(len(r) != size for r in datos):
                raise ValueError("Dimensiones inválidas")
            self.m = [[float(x) for x in row] for row in datos]

    def sumar(self, otra):
        if self.size != otra.size:
            raise ValueError("Tamaño distinto")
        res = [[self.m[i][j] + otra.m[i][j] for j in range(self.size)] for i in range(self.size)]
        return Matriz(res, size=self.size)

    def restar(self, otra):
        if self.size != otra.size:
            raise ValueError("Tamaño distinto")
        res = [[self.m[i][j] - otra.m[i][j] for j in range(self.size)] for i in range(self.size)]
        return Matriz(res, size=self.size)

    def igual(self, otra):
        if self.size != otra.size:
            return False
        return all(self.m[i][j] == otra.m[i][j] for i in range(self.size) for j in range(self.size))

    def __str__(self):
        return "\n".join(" ".join(f"{v:.1f}" for v in row) for row in self.m)

# Ejemplo rápido
if __name__ == "__main__":
    a = Matriz()  # identidad
    b = Matriz([[0.0]*10 for _ in range(10)])
    c = a.sumar(b)
    print("A:\n", a)
    print("Suma A + B:\n", c)
    print("A igual a B?", a.igual(b))
