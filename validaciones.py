import re

from excepciones import (
    ClienteInvalidoError,
    PrecioInvalidoError,
    DuracionInvalidaError
)


def validar_nombre(nombre):

    if not isinstance(nombre, str):

        raise ClienteInvalidoError(
            "El nombre debe ser texto"
        )

    if len(nombre.strip()) < 3:

        raise ClienteInvalidoError(
            "El nombre debe tener mínimo 3 caracteres"
        )

    return True


def validar_documento(documento):

    if not documento.isdigit():

        raise ClienteInvalidoError(
            "El documento debe contener solo números"
        )

    if len(documento) < 5:

        raise ClienteInvalidoError(
            "El documento debe tener mínimo 5 dígitos"
        )

    return True


def validar_correo(correo):

    patron = r'^[\\w\\.-]+@[\\w\\.-]+\\.\\w+$'

    if not re.match(patron, correo):

        raise ClienteInvalidoError(
            "Correo electrónico inválido"
        )

    return True


def validar_precio(precio):

    if not isinstance(precio, (int, float)):

        raise PrecioInvalidoError(
            "El precio debe ser numérico"
        )

    if precio <= 0:

        raise PrecioInvalidoError(
            "El precio debe ser mayor a cero"
        )

    return True


def validar_duracion(duracion):

    if not isinstance(duracion, int):

        raise DuracionInvalidaError(
            "La duración debe ser un número entero"
        )

    if duracion <= 0:

        raise DuracionInvalidaError(
            "La duración debe ser mayor a cero"
        )

    return True