from typing import List

class Fruta:
    def __init__(self, nombre: str, tipo: str, vitaminas: List[str]):
        self.nombre = nombre
        self.tipo = tipo
        self.vitaminas = list(v.upper() for v in vitaminas)

    @classmethod
    def desde_dict(cls, d):
        return cls(d["nombre"], d.get("tipo", ""), d.get("vitaminas", []))

    def nro_vitaminas(self) -> int:
        return len(self.vitaminas)

    def vitaminas_citricas(self) -> int:
        # Consideramos 'C' o que contengan 'C' como cítrica (según enunciado)
        return sum(1 for v in self.vitaminas if "C" in v.upper())

    def ordenar_vitaminas(self):
        self.vitaminas.sort()

    def __str__(self):
        return f"{self.nombre} ({self.tipo}) - Vitaminas: {', '.join(self.vitaminas)}"

# Instanciaciones (3 maneras)
if __name__ == "__main__":
    # 1) constructor directo
    f1 = Fruta("Kiwi", "Subtropical", ["K", "C", "E"])
    # 2) desde dict
    d = {"nombre": "Naranja", "tipo": "Cítrica", "vitaminas": ["C", "A"]}
    f2 = Fruta.desde_dict(d)
    # 3) usando lista y mayúsculas explícitas
    f3 = Fruta("Manzana", "Templada", ["B1", "C"])

    frutas = [f1, f2, f3]
    # b) fruta con más vitaminas
    mas = max(frutas, key=lambda x: x.nro_vitaminas())
    print("Fruta con más vitaminas:", mas)
    # c) mostrar vitaminas de fruta x (ej: Naranja)
    print("Vitaminas de Naranja:", f2.vitaminas)
    # d) cuantas vitaminas son citricas en total
    total_citricas = sum(f.vitaminas_citricas() for f in frutas)
    print("Total vitaminas cítricas:", total_citricas)
    # e) ordenar frutas alfab según nombre de sus vitaminas
    for f in frutas:
        f.ordenar_vitaminas()
    frutas_ordenadas = sorted(frutas, key=lambda fr: ",".join(fr.vitaminas))
    print("Frutas ordenadas por nombres de vitaminas:")
    for f in frutas_ordenadas:
        print(" ", f)
