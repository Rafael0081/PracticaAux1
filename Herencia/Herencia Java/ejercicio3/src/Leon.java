public class Leon extends Animal {
    public Leon(String nombre, int edad) {
        super(nombre, edad);
    }

    @Override
    public void desplazar() {
        System.out.println(nombre + " está caminando como un león.");
    }
}
