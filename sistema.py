from logger import Logger
from reserva import Reserva
from excepciones import *

class SistemaGestion:

    def __init__(self):

        self.clientes = []
        self.servicios = []
        self.reservas = []

    # =========================
    # CLIENTES
    # =========================

    def registrar_cliente(self, cliente):

        try:

            for c in self.clientes:

                if c.documento == cliente.documento:

                    raise ClienteInvalidoError(
                        "El cliente ya existe"
                    )

            self.clientes.append(cliente)

            Logger.registrar_evento(
                "Cliente registrado"
            )

        except ErrorSistema as e:

            Logger.registrar_error(e)

            print(f"Error controlado: {e}")

        except Exception as e:

            Logger.registrar_error(e)

            print("Error crítico controlado")

    # =========================
    # SERVICIOS
    # =========================

    def agregar_servicio(self, servicio):

        try:

            for s in self.servicios:

                if s.codigo == servicio.codigo:

                    raise ServicioNoDisponibleError(
                        "El servicio ya existe"
                    )

            self.servicios.append(servicio)

            Logger.registrar_evento(
                "Servicio agregado"
            )

        except ErrorSistema as e:

            Logger.registrar_error(e)

            print(f"Error controlado: {e}")

        except Exception as e:

            Logger.registrar_error(e)

            print("Error crítico controlado")

    # =========================
    # RESERVAS
    # =========================

    def crear_reserva(
        self,
        cliente,
        servicio,
        duracion
    ):

        try:

            if duracion <= 0:

                raise DuracionInvalidaError(
                    "La duración debe ser mayor a cero"
                )

            reserva = Reserva(
                cliente,
                servicio,
                duracion
            )

            self.reservas.append(reserva)

            Logger.registrar_evento(
                "Reserva creada"
            )

            return reserva

        except ErrorSistema as e:

            Logger.registrar_error(e)

            print(f"Error controlado: {e}")

        except Exception as e:

            Logger.registrar_error(e)

            print("Error crítico controlado")

    # =========================
    # LISTAR RESERVAS
    # =========================

    def listar_reservas(self):

        try:

            if not self.reservas:

                print("No hay reservas registradas")

                return

            for reserva in self.reservas:

                reserva.mostrar_reserva()

        except Exception as e:

            Logger.registrar_error(e)

            print("Error mostrando reservas")