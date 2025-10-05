public class Main {
    public static void main(String[] args) {
        Auto v1 = new Auto("ABC-123", "Carlos");
        Moto v2 = new Moto("MOTO-1", "Sofía");
        Camion v3 = new Camion("CAM-999", "Pedro");

        v1.mostrar();
        v2.mostrar();
        v3.mostrar();

        v2.cambiarConductor("Luis");
        System.out.println("Después del cambio:");
        v2.mostrar();
    }
}
