# Ejercicio3.py
class Animal:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
    def desplazar(self):
        raise NotImplementedError("Debe implementar desplazar en subclases")

class Leon(Animal):
    def desplazar(self):
        return f"{self.nombre} está caminando (paso de león)."

class Pinguino(Animal):
    def desplazar(self):
        return f"{self.nombre} está nadando."

class Canguro(Animal):
    def desplazar(self):
        return f"{self.nombre} está saltando."

if __name__ == "__main__":
    animales = [Leon("Simba",5), Pinguino("Pingu",2), Canguro("Jack",3)]
    for a in animales:
        print(a.desplazar())
