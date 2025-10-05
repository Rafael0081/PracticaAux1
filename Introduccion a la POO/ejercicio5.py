class Persona:
    def __init__(self, nombre: str, paterno: str, materno: str, edad: int, ci: str):
        self.nombre = nombre
        self.paterno = paterno
        self.materno = materno
        self.edad = edad
        self.ci = ci

    def mostrar_datos(self) -> str:
        return (f"Nombre: {self.nombre} {self.paterno} {self.materno}, "
                f"Edad: {self.edad}, CI: {self.ci}")

    def mayor_de_edad(self) -> bool:
        return self.edad >= 18

    def modificar_edad(self, nuevo: int):
        if nuevo < 0:
            raise ValueError("Edad no puede ser negativa.")
        self.edad = nuevo

    def __str__(self):
        return self.mostrar_datos()

# Ejemplo
if __name__ == "__main__":
    a = Persona("Juan", "Perez", "Lopez", 20, "1234567")
    b = Persona("Ana", "Perez", "Gomez", 17, "7654321")
    print(a.mostrar_datos())
    print("Mayor de edad?", a.mayor_de_edad())
    print(b.mostrar_datos())
    print("Mismos apellidos paternos?", a.paterno == b.paterno)
    b.modificar_edad(18)
    print("Edad modificada:", b.edad)
