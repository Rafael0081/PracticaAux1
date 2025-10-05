import java.util.ArrayList;

public class Pedido {
    private static int contador = 1;
    private int idPedido;
    private ArrayList<ProductoSimple> productos;
    private ArrayList<Integer> cantidades;
    private String estado;

    public Pedido() {
        this.idPedido = contador++;
        this.productos = new ArrayList<>();
        this.cantidades = new ArrayList<>();
        this.estado = "registrado";
    }

    public void agregarProducto(ProductoSimple p, int cantidad) {
        productos.add(p);
        cantidades.add(cantidad);
    }

    public double total() {
        double total = 0;
        for (int i = 0; i < productos.size(); i++) {
            total += productos.get(i).getPrecio() * cantidades.get(i);
        }
        return total;
    }

    @Override
    public String toString() {
        StringBuilder sb = new StringBuilder("Pedido #" + idPedido + " - Estado: " + estado + "\n");
        for (int i = 0; i < productos.size(); i++) {
            sb.append("  ").append(productos.get(i).getNombre())
                    .append(" x").append(cantidades.get(i))
                    .append(" = Bs ").append(productos.get(i).getPrecio() * cantidades.get(i))
                    .append("\n");
        }
        sb.append("Total: Bs ").append(total());
        return sb.toString();
    }
}
