class Carta:
    def __init__(self, codigo: str, remitente: str, destinatario: str, descripcion: str):
        self.codigo = codigo
        self.remitente = remitente
        self.destinatario = destinatario
        self.descripcion = descripcion

    def __str__(self):
        return f"{self.codigo}: {self.remitente} -> {self.destinatario} | {self.descripcion[:30]}..."

class Buzon:
    def __init__(self, nro: str):
        self.nro = nro
        self.cartas = []

    def agregar_carta(self, carta: Carta):
        self.cartas.append(carta)

    def contar_destinatario(self, destinatario: str) -> int:
        return sum(1 for c in self.cartas if c.destinatario == destinatario)

    def eliminar_por_codigo(self, codigo: str) -> bool:
        for i, c in enumerate(self.cartas):
            if c.codigo == codigo:
                del self.cartas[i]
                return True
        return False

    def remitentes_que_son_destinatarios(self):
        remitentes = {c.remitente for c in self.cartas}
        destinatarios = {c.destinatario for c in self.cartas}
        interseccion = remitentes & destinatarios
        # devolver lista de (persona, de quien recibio) -> busco quien envio a esa persona
        resultados = []
        for person in interseccion:
            # encontro remitentes que coincidieron con destinatarios y quienes les enviaron
            from_whom = [c.remitente for c in self.cartas if c.destinatario == person]
            resultados.append((person, list(set(from_whom))))
        return resultados

    def buscar_palabra(self, palabra: str):
        palabra = palabra.lower()
        resultados = []
        for c in self.cartas:
            if palabra in c.descripcion.lower():
                resultados.append((c.codigo, c.remitente, c.destinatario))
        return resultados

    def __str__(self):
        return f"Buzon {self.nro} - {len(self.cartas)} cartas"

# Ejemplo de uso
if __name__ == "__main__":
    # crear 3 cartas
    c1 = Carta("C123", "Juan Álvarez", "Peter Chaves", "Querido amigo, te escribo para decirte que te extraño.")
    c2 = Carta("C456", "Pepe Mujica", "Wilmer Pérez", "Una carta sobre amor y amistad.")
    c3 = Carta("C789", "Paty Vasques", "Pepe Mujica", "Noticias importantes. Contiene la palabra amor también.")
    # 3 buzones con al menos 3 cartas cada uno
    b1 = Buzon("001"); b1.agregar_carta(c1); b1.agregar_carta(c2); b1.agregar_carta(c3)
    b2 = Buzon("002"); b2.agregar_carta(c1); b2.agregar_carta(c3); b2.agregar_carta(c2)
    b3 = Buzon("003"); b3.agregar_carta(c2); b3.agregar_carta(c1); b3.agregar_carta(c3)

    # c) cuántas cartas recibió el destinatario "Pepe Mujica"
    print("Cartas recibidas por 'Pepe Mujica' en b1:", b1.contar_destinatario("Pepe Mujica"))
    # d) eliminar la carta cuyo código sea "C456"
    eliminado = b1.eliminar_por_codigo("C456")
    print("C456 eliminado en b1?", eliminado)
    # e) verificar si algún remitente ha recibido alguna carta
    inter = b1.remitentes_que_son_destinatarios()
    print("Remitentes que también son destinatarios (persona, de quién):", inter)
    # f/g) buscar palabra "amor"
    encontrados = b1.buscar_palabra("amor")
    print("Coincidencias con 'amor':")
    for cod, rem, dest in encontrados:
        print("  ", cod, rem, "->", dest)
