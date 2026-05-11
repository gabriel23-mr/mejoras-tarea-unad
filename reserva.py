from excepciones import *
from validaciones import validar_duracion


class Reserva:

    ESTADOS = [
        "pendiente",
        "confirmada",
        "cancelada",
        "procesada"
    ]

    def __init__(
        self,
        cliente,
        servicio,
        duracion
    ):

        validar_duracion(duracion)

        if not servicio.disponible:

            raise ServicioNoDisponibleError(
                "Servicio no disponible"
            )

        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "pendiente"

    # =========================
    # CAMBIO DE ESTADOS
    # =========================

    def confirmar(self):

        if self.estado == "cancelada":

            raise OperacionNoPermitidaError(
                "No se puede confirmar una reserva cancelada"
            )

        if self.estado == "procesada":

            raise OperacionNoPermitidaError(
                "La reserva ya fue procesada"
            )

        self.estado = "confirmada"

    def cancelar(self):

        if self.estado == "procesada":

            raise OperacionNoPermitidaError(
                "No se puede cancelar una reserva procesada"
            )

        if self.estado == "cancelada":

            raise OperacionNoPermitidaError(
                "La reserva ya está cancelada"
            )

        self.estado = "cancelada"

    def procesar(self):

        if self.estado != "confirmada":

            raise ReservaError(
                "La reserva debe confirmarse antes de procesarse"
            )

        self.estado = "procesada"

    # =========================
    # MOSTRAR RESERVA
    # =========================

    def mostrar_reserva(self):

        print(f"""
        ===== RESERVA =====
        Cliente: {self.cliente.get_nombre()}
        Servicio: {self.servicio.nombre}
        Duración: {self.duracion}
        Estado: {self.estado}
        """)