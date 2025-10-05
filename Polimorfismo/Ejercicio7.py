# ejercicio7_sistema.py
class Sistema:
    def __init__(self, max_admins=10, max_autos=100):
        self.admins = []
        self.autos = []  # lista de tuplas (marca, modelo, placa)
        self.max_admins = max_admins
        self.max_autos = max_autos

    # constructor alternativo con datos
    @classmethod
    def with_data(cls, admins_list, autos_list, max_admins=10, max_autos=100):
        s = cls(max_admins, max_autos)
        s.admins = list(admins_list)[:max_admins]
        s.autos = list(autos_list)[:max_autos]
        return s

    def mostrar(self):
        print("Admins:")
        for a in self.admins:
            print(" -", a)
        print("Autos:")
        for auto in self.autos:
            print(" -", auto)

    # adicionar admin (un argumento)
    def adicionar(self, *args):
        if len(args) == 1:
            admin = args[0]
            if len(self.admins) < self.max_admins:
                self.admins.append(admin)
            else:
                raise OverflowError("No hay espacio para más admins")
        elif len(args) == 3:
            # adicionar auto (marca, modelo, placa)
            if len(self.autos) < self.max_autos:
                self.autos.append((args[0], args[1], args[2]))
            else:
                raise OverflowError("No hay espacio para más autos")
        else:
            raise TypeError("adicionar acepta 1 (admin) o 3 (auto) argumentos")

# Ejemplo
if __name__ == "__main__":
    s = Sistema()
    s.adicionar("admin1")
    s.adicionar("admin2")
    s.adicionar("Toyota", "Corolla", "ABC-123")
    s.mostrar()
