# ejercicio15_labs.py
class Ordenador:
    def __init__(self, serial, numero, ram_gb, procesador, activo=True):
        self.serial = serial
        self.numero = numero
        self.ram_gb = ram_gb
        self.procesador = procesador
        self.activo = bool(activo)

    def __str__(self):
        estado = "Activo" if self.activo else "Inactivo"
        return f"{self.serial} | nro:{self.numero} | RAM:{self.ram_gb}GB | CPU:{self.procesador} | {estado}"

class Laboratorio:
    def __init__(self, nombre, capacidad):
        self.nombre = nombre
        self.capacidad = capacidad
        self.ordenadores = []  # lista de Ordenador

    def agregar(self, pc: Ordenador):
        if len(self.ordenadores) < self.capacidad:
            self.ordenadores.append(pc)
        else:
            raise OverflowError("Laboratorio lleno")

    # informacion sobrecargada: por estado, por laboratorio (todos), por RAM>8
    def informacion(self, criterio=None):
        if criterio is None:
            # muestra todos
            return list(self.ordenadores)
        elif criterio == "estado":
            return [pc for pc in self.ordenadores if pc.activo]
        elif criterio == "inactivo":
            return [pc for pc in self.ordenadores if not pc.activo]
        elif criterio == "ram_mayor_8":
            return [pc for pc in self.ordenadores if pc.ram_gb > 8]
        else:
            raise ValueError("Criterio desconocido")

    def __str__(self):
        return f"Lab {self.nombre} ({len(self.ordenadores)}/{self.capacidad})"

def trasladar(pc_seriales, desde: Laboratorio, hacia: Laboratorio):
    # mostrar antes
    print("Antes traslado:")
    print(desde)
    for pc in desde.ordenadores: print(" -", pc)
    print(hacia)
    for pc in hacia.ordenadores: print(" -", pc)

    to_move = [pc for pc in desde.ordenadores if pc.serial in pc_seriales]
    if len(to_move) != len(pc_seriales):
        raise ValueError("Algún serial no existe en el laboratorio de origen")

    if len(hacia.ordenadores) + len(to_move) > hacia.capacidad:
        raise OverflowError("No hay espacio en laboratorio destino")

    # mover
    for pc in to_move:
        desde.ordenadores.remove(pc)
        hacia.ordenadores.append(pc)

    # mostrar después
    print("\nDespués traslado:")
    print(desde)
    for pc in desde.ordenadores: print(" -", pc)
    print(hacia)
    for pc in hacia.ordenadores: print(" -", pc)

# Ejemplo
if __name__ == "__main__":
    lasin1 = Laboratorio("Lasin 1", 4)
    lasin2 = Laboratorio("Lasin 2", 4)
    pcs = [
        Ordenador("S1","001",8,"i5",True),
        Ordenador("S2","002",16,"i7",True),
        Ordenador("S3","003",4,"i3",False),
        Ordenador("S4","004",12,"i9",True),
        Ordenador("S5","005",8,"i5",True),
        Ordenador("S6","006",16,"i7",True)
    ]
    # llenar labs: 4 en lasin1, 2 en lasin2
    for pc in pcs[:4]:
        lasin1.agregar(pc)
    for pc in pcs[4:]:
        lasin2.agregar(pc)

    # mostrar info
    print("Ordenadores con RAM>8 en Lasin1:", [str(x) for x in lasin1.informacion("ram_mayor_8")])
    # trasladar dos pcs (por serial) de Lasin1 a Lasin2
    trasladar(["S1", "S2"], lasin1, lasin2)
