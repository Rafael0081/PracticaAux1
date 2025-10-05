public class Main {
    public static void main(String[] args) {
        ProductoSimple cafe = new ProductoSimple("Café", 8.0);
        ProductoSimple pastel = new ProductoSimple("Pastel", 12.5);

        Pedido pedido = new Pedido();
        pedido.agregarProducto(cafe, 2);
        pedido.agregarProducto(pastel, 1);

        System.out.println(cafe);
        System.out.println(pedido);
    }
}
