public class ServicioRecepcionMp {
    private final ValidadorRecepcionMp validador;
    private final NotificadorRecepcion notificador;

    public ServicioRecepcionMp(ValidadorRecepcionMp validador, NotificadorRecepcion notificador) {
        this.validador = validador;
        this.notificador = notificador;
    }

    public boolean registrarLote(Recepcion recepcion, RecepcionDetalle detalle) {
        if (recepcion == null) {
            notificador.notificar("Error: la recepcion no puede ser nula.");
            return false;
        }

        try {
            validador.validar(detalle);
            recepcion.agregarDetalle(detalle);
            notificador.notificar(
                    "Lote registrado: " + detalle.getProducto().getNombre()
                            + " (" + detalle.getPeso() + " kg)");
            return true;
        } catch (PesoFueraDeRangoException rangoException) {
            notificador.notificar("Rechazado por rango de peso: " + rangoException.getMessage());
            return false;
        } catch (DatosRecepcionInvalidosException datosException) {
            notificador.notificar("Rechazado por datos invalidos: " + datosException.getMessage());
            return false;
        } catch (RecepcionMpException recepcionException) {
            notificador.notificar("Rechazado por error de recepcion: " + recepcionException.getMessage());
            return false;
        }
    }
}
