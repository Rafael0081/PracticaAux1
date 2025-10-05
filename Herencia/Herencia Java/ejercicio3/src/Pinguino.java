public class Pinguino extends Animal {
    public Pinguino(String nombre, int edad) {
        super(nombre, edad);
    }

    @Override
    public void desplazar() {
        System.out.println(nombre + " está nadando como un pingüino.");
    }
}
