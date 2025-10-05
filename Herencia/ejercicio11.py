# Ejercicio11.py
class Persona:
    def __init__(self, nombre):
        self.nombre = nombre

class Empleado(Persona):
    def __init__(self, nombre, sueldo):
        super().__init__(nombre)
        self.sueldo = sueldo

class Policia:
    def __init__(self, grado):
        self.grado = grado

class JefePolicia(Empleado, Policia):
    def __init__(self, nombre, sueldo, grado, identificacion):
        Empleado.__init__(self, nombre, sueldo)
        Policia.__init__(self, grado)
        self.id = identificacion
    def mostrar(self):
        return f"{self.nombre} - Sueldo: {self.sueldo} - Grado: {self.grado}"

if __name__ == "__main__":
    j1 = JefePolicia("Carlos", 8000, "Comisario", "JP-01")
    j2 = JefePolicia("Miguel", 7500, "Comisario", "JP-02")
    print(j1.mostrar())
    print(j2.mostrar())
    # quien tiene mayor sueldo
    mayor = j1 if j1.sueldo > j2.sueldo else j2
    print("Mayor sueldo:", mayor.nombre)
    # comparar grado
    print("Mismo grado?", j1.grado == j2.grado)
