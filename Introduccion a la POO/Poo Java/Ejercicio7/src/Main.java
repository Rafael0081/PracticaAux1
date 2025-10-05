public class Main {
    public static void main(String[] args) {
        Mascota m1 = new Mascota("Rex", "Perro", 60);
        Mascota m2 = new Mascota("Mia", "Gato", 30);

        System.out.println(m1);
        m1.alimentar();
        System.out.println("Después de alimentar: " + m1);
        m1.jugar();
        System.out.println("Después de jugar: " + m1);

        System.out.println();

        System.out.println(m2);
        m2.alimentar();
        System.out.println("Después de alimentar: " + m2);
        m2.jugar();
        System.out.println("Después de jugar: " + m2);
    }
}
