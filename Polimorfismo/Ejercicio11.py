# ejercicio11_crucero.py
class Pasajero:
    def __init__(self, nombre, nroHabitacion, costoPasaje, genero):
        self.nombre = nombre
        self.nroHabitacion = nroHabitacion
        self.costoPasaje = float(costoPasaje)
        self.genero = genero  # 'M' o 'F'

    def __str__(self):
        return f"{self.nombre} (hab {self.nroHabitacion}) - {self.costoPasaje} - {self.genero}"

class Crucero:
    def __init__(self, nombre):
        self.nombre = nombre
        self.pasajeros = []  # lista de Pasajero

    # "++" -> leer/añadir pasajeros: usaremos __pos__ para añadir una lista pasada previamente
    def __pos__(self):
        # placeholder: no hace I/O; retorna self para encadenar
        return self

    # "--" -> mostrar: usar __neg__ para mostrar
    def __neg__(self):
        for p in self.pasajeros:
            print(p)
        return self

    def agregar_pasajero(self, p: Pasajero):
        self.pasajeros.append(p)

    def total_cost(self):
        return sum(p.costoPasaje for p in self.pasajeros)

    # == : comparar totales de pasajes
    def __eq__(self, other):
        if not isinstance(other, Crucero):
            return False
        return abs(self.total_cost() - other.total_cost()) < 1e-9

    # + : comprobar si tienen misma cantidad de pasajeros
    def __add__(self, other):
        if not isinstance(other, Crucero):
            raise TypeError
        return len(self.pasajeros) == len(other.pasajeros)

    # - : devuelve (mujeres, hombres)
    def __sub__(self, other):
        # si other es None, devolvemos conteo en self; si other es otro crucero, sumar ambos
        def conteo(cr):
            m = sum(1 for p in cr.pasajeros if p.genero.upper() == 'F')
            h = sum(1 for p in cr.pasajeros if p.genero.upper() == 'M')
            return (m, h)
        if other is None:
            return conteo(self)
        elif isinstance(other, Crucero):
            m1,h1 = conteo(self)
            m2,h2 = conteo(other)
            return (m1+m2, h1+h2)
        else:
            raise TypeError

# Ejemplo
if __name__ == "__main__":
    c1 = Crucero("Mar Azul")
    c2 = Crucero("Olas")
    p1 = Pasajero("Juan Vargas", 502, 500, 'M')
    p2 = Pasajero("Martina Vasques", 603, 1000, 'F')
    p3 = Pasajero("Wilmer Montero", 401, 925, 'M')

    c1.agregar_pasajero(p1)
    c1.agregar_pasajero(p2)
    c2.agregar_pasajero(p3)

    print("Total costo c1:", c1.total_cost())
    print("c1 == c2 ?", c1 == c2)
    print("¿Misma cantidad pasajeros?", (c1 + c2))
    print("Conteo c1 (mujeres,hombres):", (c1 - None))
    print("Conteo c1 + c2:", (c1 - c2))
    -c1  # mostrar pasajeros de c1
