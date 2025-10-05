public class ProductoSimple {
    private String nombre;
    private double precio;

    public ProductoSimple(String nombre, double precio) {
        this.nombre = nombre;
        this.precio = precio;
    }

    public String getNombre() {
        return nombre;
    }

    public double getPrecio() {
        return precio;
    }

    public void setNombre(String nombre) {
        this.nombre = nombre;
    }

    public void setPrecio(double precio) {
        if (precio < 0)
            throw new IllegalArgumentException("Precio no puede ser negativo");
        this.precio = precio;
    }

    @Override
    public String toString() {
        return nombre + " - Bs " + precio;
    }
}
