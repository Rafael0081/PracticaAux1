public class Main {
    public static void main(String[] args) {
        Producto p = new Producto("Jugo", 5.0, 10);
        System.out.println(p);
        boolean venta = p.vender(3);
        System.out.println("Venta exitosa: " + venta);
        System.out.println(p);
        p.reabastecer(5);
        System.out.println("Después de reabastecer: " + p);
    }
}
