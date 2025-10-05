public class Videojuego {
    private String nombre;
    private String plataforma;
    private int cantidadJugadores;

    public Videojuego() {
        this.nombre = "Desconocido";
        this.plataforma = "PC";
        this.cantidadJugadores = 0;
    }

    public Videojuego(String nombre, String plataforma) {
        this.nombre = nombre;
        this.plataforma = plataforma;
        this.cantidadJugadores = 0;
    }

    public Videojuego(String nombre, String plataforma, int cantidadJugadores) {
        this.nombre = nombre;
        this.plataforma = plataforma;
        this.cantidadJugadores = cantidadJugadores;
    }

    public void agregarJugadores() {
        this.cantidadJugadores += 1;
    }

    public void agregarJugadores(int n) {
        this.cantidadJugadores += n;
    }

    public void mostrar() {
        System.out.println("Videojuego: " + nombre +
                " | Plataforma: " + plataforma +
                " | Jugadores: " + cantidadJugadores);
    }

    public static void main(String[] args) {
        Videojuego v1 = new Videojuego();
        Videojuego v2 = new Videojuego("AventurasX", "PS5");
        Videojuego v3 = new Videojuego("MultiWar", "PC", 4);

        v2.agregarJugadores();
        v3.agregarJugadores(3);

        v1.mostrar();
        v2.mostrar();
        v3.mostrar();
    }
}
