public class Canguro extends Animal {
    public Canguro(String nombre, int edad) {
        super(nombre, edad);
    }

    @Override
    public void desplazar() {
        System.out.println(nombre + " está saltando como un canguro.");
    }
}
