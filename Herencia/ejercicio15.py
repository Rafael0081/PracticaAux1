# Ejercicio15.py
class Nadador:
    def __init__(self, estiloNatacion):
        self.estiloNatacion = estiloNatacion
    def nadar(self):
        return f"Nadando estilo {self.estiloNatacion}"

class Ciclista:
    def __init__(self, tipoBicicleta):
        self.tipoBicicleta = tipoBicicleta
    def pedalear(self):
        return f"Pedaleando en bicicleta tipo {self.tipoBicicleta}"

class Corredor:
    def __init__(self, distanciaPreferida):
        self.distanciaPreferida = distanciaPreferida
    def correr(self):
        return f"Corriendo una distancia de {self.distanciaPreferida} km"

class Triatleta(Nadador, Ciclista, Corredor):
    def __init__(self, estiloNatacion, tipoBicicleta, distanciaPreferida, nombre):
        Nadador.__init__(self, estiloNatacion)
        Ciclista.__init__(self, tipoBicicleta)
        Corredor.__init__(self, distanciaPreferida)
        self.nombre = nombre

if __name__ == "__main__":
    t = Triatleta("Crol", "Ruta", 10, "Marcos")
    print(t.nombre)
    print(t.nadar())
    print(t.pedalear())
    print(t.correr())
