public class Vehiculo {
    protected String placa;
    protected String conductor;

    public Vehiculo(String placa, String conductor) {
        this.placa = placa;
        this.conductor = conductor;
    }

    public void mostrar() {
        System.out.println("Placa: " + placa + " - Conductor: " + conductor);
    }

    public void cambiarConductor(String nuevo) {
        this.conductor = nuevo;
    }
}
