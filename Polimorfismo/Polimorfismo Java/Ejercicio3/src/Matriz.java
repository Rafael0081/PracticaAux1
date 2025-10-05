public class Matriz {
    private float[][] m;
    private int size = 10;

    public Matriz() {
        m = new float[size][size];
        for (int i = 0; i < size; i++)
            for (int j = 0; j < size; j++)
                m[i][j] = (i == j) ? 1 : 0;
    }

    public Matriz(float[][] datos) {
        this();
        if (datos.length == size && datos[0].length == size) {
            for (int i = 0; i < size; i++)
                for (int j = 0; j < size; j++)
                    m[i][j] = datos[i][j];
        } else {
            System.out.println("Dimensiones inválidas, usando matriz identidad.");
        }
    }

    public Matriz sumar(Matriz otra) {
        Matriz res = new Matriz();
        for (int i = 0; i < size; i++)
            for (int j = 0; j < size; j++)
                res.m[i][j] = this.m[i][j] + otra.m[i][j];
        return res;
    }

    public Matriz restar(Matriz otra) {
        Matriz res = new Matriz();
        for (int i = 0; i < size; i++)
            for (int j = 0; j < size; j++)
                res.m[i][j] = this.m[i][j] - otra.m[i][j];
        return res;
    }

    public boolean igual(Matriz otra) {
        for (int i = 0; i < size; i++)
            for (int j = 0; j < size; j++)
                if (this.m[i][j] != otra.m[i][j])
                    return false;
        return true;
    }

    public void mostrar() {
        for (int i = 0; i < size; i++) {
            for (int j = 0; j < size; j++)
                System.out.print(m[i][j] + " ");
            System.out.println();
        }
    }

    public static void main(String[] args) {
        Matriz a = new Matriz();
        Matriz b = new Matriz();
        Matriz c = a.sumar(b);
        System.out.println("Matriz resultado:");
        c.mostrar();
        System.out.println("¿Son iguales? " + a.igual(b));
    }
}
