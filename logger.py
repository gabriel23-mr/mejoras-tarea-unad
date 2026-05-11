from datetime import datetime


class Logger:

    ARCHIVO_LOG = "logs.txt"

    @staticmethod
    def registrar_evento(mensaje):

        try:

            fecha = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            with open(
                Logger.ARCHIVO_LOG,
                "a",
                encoding="utf-8"
            ) as archivo:

                archivo.write(
                    f"[EVENTO] [{fecha}] -> {mensaje}\n"
                )

        except Exception as e:

            print(f"Error logger: {e}")

    @staticmethod
    def registrar_error(error):

        try:

            fecha = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            with open(
                Logger.ARCHIVO_LOG,
                "a",
                encoding="utf-8"
            ) as archivo:

                archivo.write(
                    f"[ERROR] [{fecha}] -> {error}\n"
                )

        except Exception as e:

            print(f"Error logger: {e}")

    @staticmethod
    def registrar_advertencia(mensaje):

        try:

            fecha = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            with open(
                Logger.ARCHIVO_LOG,
                "a",
                encoding="utf-8"
            ) as archivo:

                archivo.write(
                    f"[ADVERTENCIA] [{fecha}] -> {mensaje}\n"
                )

        except Exception as e:

            print(f"Error logger: {e}")