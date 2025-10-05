public class Main {
    public static void main(String[] args) {
        Persona a = new Persona("Juan", "Pérez", "López", 20, "1234567");
        Persona b = new Persona("Ana", "Pérez", "Gómez", 17, "7654321");

        System.out.println(a);
        System.out.println("¿Es mayor de edad? " + a.esMayorDeEdad());
        System.out.println(b);
        System.out.println("¿Mismo apellido paterno? " + a.paterno.equals(b.paterno));

        b.modificarEdad(18);
        System.out.println("Edad modificada: " + b);
    }
}
