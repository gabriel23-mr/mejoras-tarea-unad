from cliente import Cliente
from servicio import *
from sistema import SistemaGestion
from logger import Logger

sistema = SistemaGestion()

# =========================
# FUNCIONES AUXILIARES
# =========================

def mostrar_menu():

    print("""
    ===================================
           SOFTWARE FJ
    Sistema de Gestión Empresarial
    ===================================

    1. Registrar cliente
    2. Crear servicio sala
    3. Crear servicio equipo
    4. Crear asesoría
    5. Crear reserva
    6. Listar reservas
    7. Simulación automática
    0. Salir
    """)


# =========================
# REGISTRO CLIENTE
# =========================

def registrar_cliente():

    try:

        documento = input("Documento: ").strip()
        nombre = input("Nombre: ").strip()
        correo = input("Correo: ").strip()

        if not documento or not nombre or not correo:
            print("Todos los campos son obligatorios")
            return

        cliente = Cliente(
            documento,
            nombre,
            correo
        )

        sistema.registrar_cliente(cliente)

        print("Cliente registrado correctamente")

    except ValueError:

        print("Datos inválidos")

    except Exception as e:

        Logger.registrar_error(f"Error creando cliente: {e}")

        print(f"Error creando cliente: {e}")

    finally:

        print("Proceso finalizado")


# =========================
# CREAR SERVICIO SALA
# =========================

def crear_sala():

    try:

        codigo = input("Código: ").strip()
        nombre = input("Nombre: ").strip()

        if not codigo or not nombre:
            print("Código y nombre son obligatorios")
            return

        precio = float(input("Precio: "))
        capacidad = int(input("Capacidad: "))

        if precio <= 0:
            print("El precio debe ser mayor a cero")
            return

        if capacidad <= 0:
            print("La capacidad debe ser mayor a cero")
            return

        sala = ReservaSala(
            codigo,
            nombre,
            precio,
            capacidad
        )

        sistema.agregar_servicio(sala)

        print("Sala creada correctamente")

    except ValueError:

        print("Precio o capacidad inválidos")

    except Exception as e:

        Logger.registrar_error(f"Error creando sala: {e}")

        print(f"Error: {e}")

    finally:

        print("Proceso de creación de sala finalizado")


# =========================
# CREAR SERVICIO EQUIPO
# =========================

def crear_equipo():

    try:

        codigo = input("Código: ").strip()
        nombre = input("Nombre: ").strip()
        tipo = input("Tipo equipo: ").strip()

        if not codigo or not nombre or not tipo:
            print("Todos los campos son obligatorios")
            return

        precio = float(input("Precio: "))

        if precio <= 0:
            print("El precio debe ser mayor a cero")
            return

        equipo = AlquilerEquipo(
            codigo,
            nombre,
            precio,
            tipo
        )

        sistema.agregar_servicio(equipo)

        print("Equipo creado correctamente")

    except ValueError:

        print("Precio inválido")

    except Exception as e:

        Logger.registrar_error(f"Error creando equipo: {e}")

        print(f"Error: {e}")

    finally:

        print("Proceso finalizado")


# =========================
# CREAR ASESORÍA
# =========================

def crear_asesoria():

    try:

        codigo = input("Código: ").strip()
        nombre = input("Nombre: ").strip()
        especialista = input("Especialista: ").strip()

        if not codigo or not nombre or not especialista:
            print("Todos los campos son obligatorios")
            return

        precio = float(input("Precio: "))

        if precio <= 0:
            print("El precio debe ser mayor a cero")
            return

        asesoria = AsesoriaEspecializada(
            codigo,
            nombre,
            precio,
            especialista
        )

        sistema.agregar_servicio(asesoria)

        print("Asesoría creada correctamente")

    except ValueError:

        print("Precio inválido")

    except Exception as e:

        Logger.registrar_error(f"Error creando asesoría: {e}")

        print(f"Error: {e}")

    finally:

        print("Proceso finalizado")


# =========================
# CREAR RESERVA
# =========================

def crear_reserva():

    try:

        if not sistema.clientes:
            print("No hay clientes")
            return

        if not sistema.servicios:
            print("No hay servicios")
            return

        print("\nCLIENTES")

        for i, cliente in enumerate(sistema.clientes):

            print(
                i,
                cliente.get_nombre()
            )

        indice_cliente = int(
            input("Seleccione cliente: ")
        )

        if indice_cliente < 0 or indice_cliente >= len(sistema.clientes):

            print("Cliente inválido")

            return

        print("\nSERVICIOS")

        for i, servicio in enumerate(sistema.servicios):

            print(
                i,
                servicio.nombre
            )

        indice_servicio = int(
            input("Seleccione servicio: ")
        )

        if indice_servicio < 0 or indice_servicio >= len(sistema.servicios):

            print("Servicio inválido")

            return

        duracion = int(
            input("Duración: ")
        )

        if duracion <= 0:

            print("La duración debe ser mayor a cero")

            return

        reserva = sistema.crear_reserva(
            sistema.clientes[indice_cliente],
            sistema.servicios[indice_servicio],
            duracion
        )

        if reserva:

            reserva.confirmar()

            reserva.procesar()

            print("Reserva completada")

    except ValueError:

        print("Debe ingresar números válidos")

    except Exception as e:

        Logger.registrar_error(f"Error creando reserva: {e}")

        print(f"Error: {e}")

    finally:

        print("Proceso de reserva finalizado")


# =========================
# SIMULACIÓN AUTOMÁTICA
# =========================

def simulacion():

    print("""
    ===================================
         SIMULACIÓN AUTOMÁTICA
    ===================================
    """)

    operaciones = 0

    datos_validos = [

        ("10001", "Carlos Ramirez", "carlos@gmail.com"),

        ("10002", "Laura Torres", "laura@gmail.com"),

        ("10003", "Andres Perez", "andres@gmail.com")

    ]

    for doc, nom, correo in datos_validos:

        try:

            cliente = Cliente(doc, nom, correo)

            sistema.registrar_cliente(cliente)

            print(f"Cliente válido -> {nom}")

            operaciones += 1

        except Exception as e:

            print(e)

    datos_invalidos = [

        ("abc", "Juan", "juan@gmail.com"),

        ("100", "A", "correo_mal"),

        ("", "", "")

    ]

    for doc, nom, correo in datos_invalidos:

        try:

            cliente = Cliente(doc, nom, correo)

            sistema.registrar_cliente(cliente)

        except Exception as e:

            Logger.registrar_error(e)

            print(f"Cliente inválido -> {e}")

            operaciones += 1

    try:

        sala = ReservaSala(
            "S01",
            "Sala Premium",
            200000,
            20
        )

        sistema.agregar_servicio(sala)

        print("Servicio válido -> Sala")

        operaciones += 1

    except Exception as e:

        print(e)

    try:

        servicio_malo = ReservaSala(
            "S02",
            "Sala Defectuosa",
            -5000,
            10
        )

    except Exception as e:

        Logger.registrar_error(e)

        print(f"Servicio inválido -> {e}")

        operaciones += 1

    try:

        reserva = sistema.crear_reserva(
            sistema.clientes[0],
            sistema.servicios[0],
            3
        )

        if reserva:

            reserva.confirmar()

            reserva.procesar()

            print("Reserva válida")

            operaciones += 1

    except Exception as e:

        print(e)

    try:

        reserva_error = sistema.crear_reserva(
            sistema.clientes[0],
            sistema.servicios[0],
            -2
        )

    except Exception as e:

        Logger.registrar_error(e)

        print(f"Reserva inválida -> {e}")

        operaciones += 1

    print(f"""
    ===================================
    Operaciones ejecutadas: {operaciones}
    Simulación finalizada
    ===================================
    """)


# =========================
# BUCLE PRINCIPAL
# =========================

while True:

    try:

        mostrar_menu()

        opcion = input("Seleccione opción: ")

        opciones_validas = ["0", "1", "2", "3", "4", "5", "6", "7"]

        if opcion not in opciones_validas:

            print("Seleccione una opción válida")

            continue

        if opcion == "1":
            registrar_cliente()

        elif opcion == "2":
            crear_sala()

        elif opcion == "3":
            crear_equipo()

        elif opcion == "4":
            crear_asesoria()

        elif opcion == "5":
            crear_reserva()

        elif opcion == "6":
            sistema.listar_reservas()

        elif opcion == "7":
            simulacion()

        elif opcion == "0":

            print("Saliendo del sistema")

            break

    except Exception as e:

        Logger.registrar_error(e)

        print("Error crítico controlado")