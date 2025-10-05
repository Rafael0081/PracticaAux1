# ejercicio13_mp4.py
class Cancion:
    def __init__(self, nombre, artista, peso_kb):
        self.nombre = nombre
        self.artista = artista
        self.peso_kb = int(peso_kb)

    def __str__(self):
        return f"{self.nombre} - {self.artista} ({self.peso_kb}KB)"

class Video:
    def __init__(self, nombre, artista, peso_mg):
        self.nombre = nombre
        self.artista = artista
        self.peso_mg = int(peso_mg)

    def __str__(self):
        return f"{self.nombre} - {self.artista} ({self.peso_mg}MB)"

class MP4:
    def __init__(self, capacidad_kb=10_000_000):  # ejemplo: 10GB en KB
        self.capacidad_kb = capacidad_kb
        self.canciones = []
        self.videos = []

    def espacio_usado_kb(self):
        songs = sum(c.peso_kb for c in self.canciones)
        vids = sum(v.peso_mg * 1024 for v in self.videos)  # MB -> KB
        return songs + vids

    def espacio_disponible_kb(self):
        return max(0, self.capacidad_kb - self.espacio_usado_kb())

    # borrar por nombre
    def borrar_por_nombre(self, nombre):
        before = len(self.canciones)
        self.canciones = [c for c in self.canciones if c.nombre != nombre]
        return before - len(self.canciones)

    # borrar por artista
    def borrar_por_artista(self, artista):
        before = len(self.canciones)
        self.canciones = [c for c in self.canciones if c.artista != artista]
        return before - len(self.canciones)

    # borrar por nombre y peso
    def borrar_por_nombre_peso(self, nombre, peso_kb):
        before = len(self.canciones)
        self.canciones = [c for c in self.canciones if not (c.nombre==nombre and c.peso_kb==peso_kb)]
        return before - len(self.canciones)

    # Sobrecarga + : añadir canción
    def __add__(self, cancion):
        if not isinstance(cancion, Cancion):
            raise TypeError("Se puede sumar solo Cancion")
        if any(c.nombre == cancion.nombre and c.artista == cancion.artista for c in self.canciones):
            print("La canción ya existe.")
            return self
        if cancion.peso_kb <= self.espacio_disponible_kb():
            self.canciones.append(cancion)
        else:
            print("No hay espacio para la canción.")
        return self

    # Sobrecarga - : añadir video
    def __sub__(self, video):
        if not isinstance(video, Video):
            raise TypeError("Se puede restar solo Video")
        size_kb = video.peso_mg * 1024
        if size_kb <= self.espacio_disponible_kb():
            self.videos.append(video)
        else:
            print("No hay espacio para el video.")
        return self

    def mostrar_estado(self):
        print("Capacidad (KB):", self.capacidad_kb)
        print("Usado (KB):", self.espacio_usado_kb())
        print("Disponible (KB):", self.espacio_disponible_kb())
        print("Canciones:")
        for c in self.canciones: print(" -", c)
        print("Videos:")
        for v in self.videos: print(" -", v)

# Ejemplo
if __name__ == "__main__":
    mp = MP4(capacidad_kb=500000)  # ~500MB
    s1 = Cancion("Back To Black", "Amy Winehouse", 100_000)
    s2 = Cancion("Lost On You", "LP", 150_000)
    v1 = Video("Heathens", "twenty one pilots", 50)  # MB

    mp = mp + s1
    mp = mp + s2
    mp = mp - v1
    mp.mostrar_estado()
    mp.borrar_por_artista("LP")
    print("Después de borrar:")
    mp.mostrar_estado()
