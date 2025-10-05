public class Celular {
    private String nroTel;
    private String dueno;
    private double espacio;
    private double ram;
    private int nroApp;

    public Celular(String nroTel, String dueno, double espacio, double ram, int nroApp) {
        this.nroTel = nroTel;
        this.dueno = dueno;
        this.espacio = espacio;
        this.ram = ram;
        this.nroApp = nroApp;
    }

    public void incrementar() {
        this.nroApp += 10;
    }

    public void decrementar() {
        this.espacio = Math.max(0, this.espacio - 5);
    }

    public void mostrar() {
        System.out.println("Tel: " + nroTel + " | Dueño: " + dueno +
                " | Espacio: " + espacio + "GB | RAM: " + ram +
                "GB | Apps: " + nroApp);
    }

    public static void main(String[] args) {
        Celular c = new Celular("7654321", "Ana", 32, 4, 12);
        System.out.println("Antes:");
        c.mostrar();

        c.incrementar();
        c.decrementar();

        System.out.println("Después:");
        c.mostrar();
    }
}
