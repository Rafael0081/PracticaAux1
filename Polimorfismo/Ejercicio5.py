# ejercicio5_celular.py
class Celular:
    def __init__(self, nroTel, dueno, espacio_gb, ram_gb, nroApp):
        self.nroTel = nroTel
        self.dueno = dueno
        self.espacio_gb = float(espacio_gb)
        self.ram_gb = float(ram_gb)
        self.nroApp = int(nroApp)

    # Simular ++ => usar +obj
    def __pos__(self):
        self.nroApp += 10
        return self

    # Simular -- => usar -obj (disminuir espacio en 5 GB)
    def __neg__(self):
        self.espacio_gb = max(0.0, self.espacio_gb - 5.0)
        return self

    def __str__(self):
        return f"Tel:{self.nroTel}, Dueño:{self.dueno}, Espacio:{self.espacio_gb}GB, RAM:{self.ram_gb}GB, Apps:{self.nroApp}"

# Ejemplo
if __name__ == "__main__":
    c = Celular("7654321", "Ana", 32, 4, 12)
    print("Antes:", c)
    +c   # suma 10 apps
    -c   # reduce espacio 5GB
    print("Después:", c)
