# Ejercicio7.py
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
    def mostrar(self):
        return f"{self.nombre} - {self.edad} años"

class Estudiante(Persona):
    def modificarEdad(self, nueva):
        self.edad = nueva

class Docente(Persona):
    pass

def promedio_estudiantes(estudiantes):
    if not estudiantes: return 0
    return sum(e.edad for e in estudiantes) / len(estudiantes)

if __name__ == "__main__":
    s1 = Estudiante("Ana", 20)
    s2 = Estudiante("Luis", 22)
    d = Docente("Rosa", 22)
    print(s1.mostrar(), s2.mostrar(), d.mostrar())
    print("Promedio edad estudiantes:", promedio_estudiantes([s1, s2]))
    s1.modificarEdad(21)
    print("Después modificar edad:", s1.mostrar())
    print("Alguno estudiante tiene misma edad que docente?",
          any(e.edad == d.edad for e in [s1, s2]))
