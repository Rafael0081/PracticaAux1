# Ejercicio1.py
class Persona:
    def __init__(self, nombre, carnet, edad):
        self.nombre = nombre
        self.carnet = carnet
        self.edad = edad
    def mostrar(self):
        return f"Persona: {self.nombre}, {self.carnet}, {self.edad} años"

class Estudiante(Persona):
    def __init__(self, nombre, carnet, edad, carrera):
        super().__init__(nombre, carnet, edad)
        self.carrera = carrera
    def mostrar(self):
        return f"Estudiante: {self.nombre}, {self.carnet}, {self.carrera}"

class Docente(Persona):
    def __init__(self, nombre, carnet, edad, asignatura, dicta=False):
        super().__init__(nombre, carnet, edad)
        self.asignatura = asignatura
        self.dicta = dicta
    def mostrar(self):
        return f"Docente: {self.nombre}, {self.carnet}, {self.asignatura}"
    def dicta_clase(self):
        return self.dicta

# Ejemplo de uso
if __name__ == "__main__":
    e = Estudiante("Ana", "2025-001", 20, "Informatica")
    d = Docente("Luis", "D-100", 45, "Programacion II", dicta=True)
    print(e.mostrar())
    print(d.mostrar(), "-> dicta clases?", d.dicta_clase())
