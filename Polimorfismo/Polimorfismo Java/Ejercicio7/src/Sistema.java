import java.util.ArrayList;

public class Sistema {
    private ArrayList<String> admins;
    private ArrayList<String> autos;
    private int maxAdmins;
    private int maxAutos;

    public Sistema() {
        this(10, 100);
    }

    public Sistema(int maxAdmins, int maxAutos) {
        this.maxAdmins = maxAdmins;
        this.maxAutos = maxAutos;
        this.admins = new ArrayList<>();
        this.autos = new ArrayList<>();
    }

    public void mostrar() {
        System.out.println("Administradores:");
        for (String a : admins) System.out.println(" - " + a);
        System.out.println("Autos:");
        for (String a : autos) System.out.println(" - " + a);
    }

    public void adicionar(String admin) {
        if (admins.size() < maxAdmins)
            admins.add(admin);
        else
            System.out.println("No hay espacio para más administradores.");
    }

    public void adicionar(String marca, String modelo, String placa) {
        if (autos.size() < maxAutos)
            autos.add(marca + " " + modelo + " (" + placa + ")");
        else
            System.out.println("No hay espacio para más autos.");
    }

    public static void main(String[] args) {
        Sistema s = new Sistema();
        s.adicionar("Admin1");
        s.adicionar("Admin2");
        s.adicionar("Toyota", "Corolla", "ABC-123");
        s.adicionar("Nissan", "Versa", "XYZ-789");
        s.mostrar();
    }
}
