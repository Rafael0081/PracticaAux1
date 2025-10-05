# Ejercicio13.py
class Empleado:
    def __init__(self, nombre, sueldoBase):
        self.nombre = nombre
        self.sueldoBase = sueldoBase
    # SueldoTotal: opcional horas_extra y tasa_por_hora (sobrecarga via parámetros opcionales)
    def SueldoTotal(self, horas_extra=0, sueldo_hora=0):
        return self.sueldoBase + horas_extra * sueldo_hora

class Chef(Empleado):
    pass

class Mesero(Empleado):
    def __init__(self, nombre, sueldoBase, propina=0):
        super().__init__(nombre, sueldoBase)
        self.propina = propina
    def SueldoTotal(self, horas_extra=0, sueldo_hora=0):
        return super().SueldoTotal(horas_extra, sueldo_hora) + self.propina

class Administrativo(Empleado):
    pass

if __name__ == "__main__":
    chef = Chef("Pedro", 5000)
    mes1 = Mesero("Ana", 3000, propina=200)
    mes2 = Mesero("Carlos", 3200, propina=150)
    adm1 = Administrativo("Laura", 3500)
    empleados = [chef, mes1, mes2, adm1]
    # a) Instanciar: hecho arriba
    # b) Mostrar empleados con sueldoBase == X
    X = 3200
    print("Empleados con sueldoBase==X:")
    for e in empleados:
        if e.sueldoBase == X:
            print(e.nombre)
    # c) calcular SueldoTotal (ejemplo con horas extra)
    print("SueldoTotal ejemplos:")
    print(chef.nombre, chef.SueldoTotal(2, 50))
    print(mes1.nombre, mes1.SueldoTotal(3, 30))
