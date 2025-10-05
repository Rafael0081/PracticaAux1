# Ejercicio9.py
class Politico:
    def __init__(self, profesion, anosExp):
        self.profesion = profesion
        self.anosExp = anosExp

class Partido:
    def __init__(self, nombreP, rol):
        self.nombreP = nombreP
        self.rol = rol

class Presidente(Politico, Partido):
    def __init__(self, nombre, apellido, profesion, anosExp, nombreP, rol):
        Politico.__init__(self, profesion, anosExp)
        Partido.__init__(self, nombreP, rol)
        self.nombre = nombre
        self.apellido = apellido

    def mostrar(self):
        return f"{self.nombre} {self.apellido} - Partido: {self.nombreP}, Profesión: {self.profesion}"

# instanciación de dos formas:
p1 = Presidente("Juan","Perez","Abogado",10,"Partido A","Presidente")
p2 = Presidente("Maria","Lopez","Economista",8,"Partido B","Presidente")

if __name__ == "__main__":
    lista = [p1, p2, Presidente("Luis","Gomez","Ingeniero",12,"Partido C","Presidente")]
    # buscar por nombre x
    nombre_x = "Luis"
    for p in lista:
        if p.nombre == nombre_x:
            print("Encontrado:", p.mostrar())
