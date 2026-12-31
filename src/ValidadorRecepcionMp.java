public class ValidadorRecepcionMp {
    public static final double PESO_MINIMO_PERMITIDO = 0.0;

    public void validar(RecepcionDetalle detalle) throws RecepcionMpException {
        if (detalle == null) {
            throw new DatosRecepcionInvalidosException("El detalle de recepcion no puede ser nulo.");
        }

        Producto producto = detalle.getProducto();
        if (producto == null) {
            throw new DatosRecepcionInvalidosException("El producto del detalle no puede ser nulo.");
        }

        Balanza balanza = detalle.getBalanza();
        if (balanza == null) {
            throw new DatosRecepcionInvalidosException("La balanza del detalle no puede ser nula.");
        }

        if (esTextoVacio(producto.getEspecie())) {
            throw new DatosRecepcionInvalidosException("La especie del producto no puede estar vacia.");
        }

        if (esTextoVacio(producto.getNombre())) {
            throw new DatosRecepcionInvalidosException("El nombre del producto no puede estar vacio.");
        }

        double peso = detalle.getPeso();
        if (peso <= PESO_MINIMO_PERMITIDO) {
            throw new DatosRecepcionInvalidosException(
                "El peso registrado (" + peso + ") debe ser mayor a " + PESO_MINIMO_PERMITIDO + "."
            );
        }

        if (peso < producto.getPesoMinimo() || peso > producto.getPesoMaximo()) {
            throw new PesoFueraDeRangoException(
                "El peso " + peso + " kg esta fuera del rango permitido ["
                + producto.getPesoMinimo() + " - " + producto.getPesoMaximo() + "] kg."
            );
        }
    }

    private boolean esTextoVacio(String texto) {
        return texto == null || texto.trim().isEmpty();
    }
}
