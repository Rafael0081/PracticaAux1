public class Persona {
    private String nombre;
    public String paterno;
    private String materno;
    private int edad;
    private String ci;

    public Persona(String nombre, String paterno, String materno, int edad, String ci) {
        this.nombre = nombre;
        this.paterno = paterno;
        this.materno = materno;
        this.edad = edad;
        this.ci = ci;
    }

    public String mostrarDatos() {
        return "Nombre: " + nombre + " " + paterno + " " + materno +
                ", Edad: " + edad + ", CI: " + ci;
    }

    public boolean esMayorDeEdad() {
        return edad >= 18;
    }

    public void modificarEdad(int nuevaEdad) {
        if (nuevaEdad < 0) {
            throw new IllegalArgumentException("Edad no puede ser negativa");
        }
        this.edad = nuevaEdad;
    }

    @Override
    public String toString() {
        return mostrarDatos();
    }
}
