from prettytable import PrettyTable


def formatear(valor):
    """Muestra los booleanos como Sí o No, y el resto tal como viene."""
    if isinstance(valor, bool):
        return "Sí" if valor else "No"
    return valor


def aplanar(registro, prefijo=""):
    """Convierte datos anidados en una lista simple: address -> address.city, etc."""
    filas = []
    for campo, valor in registro.items():
        if isinstance(valor, dict):
            filas.extend(aplanar(valor, f"{prefijo}{campo}."))
        else:
            filas.append([f"{prefijo}{campo}", formatear(valor)])
    return filas


def mostrar_error(resultado):
    """Informa un error HTTP (con su código) o un fallo de conexión (sin código)."""
    if resultado["codigo"] is None:
        print(f"\nError: {resultado['mensaje']}")
    else:
        print(f"\nError HTTP {resultado['codigo']}: {resultado['mensaje']}")


def mostrar_listado(resultado, columnas, crear_fila):
    """Muestra muchos registros: una fila por registro."""
    if not resultado["exito"]:
        mostrar_error(resultado)
        return
    tabla = PrettyTable(columnas)
    tabla.align = "l"
    tabla.max_width = 40
    for registro in resultado["datos"]:
        tabla.add_row(crear_fila(registro))
    print(tabla)
    print(f"Total de registros: {len(resultado['datos'])}")


def mostrar_registro(resultado, titulo):
    """Muestra un solo registro: una fila por campo."""
    if not resultado["exito"]:
        mostrar_error(resultado)
        return
    tabla = PrettyTable(["Campo", "Valor"])
    tabla.align = "l"
    tabla.max_width = 60
    tabla.add_rows(aplanar(resultado["datos"]))
    print(f"\n{titulo} (código HTTP {resultado['codigo']})")
    print(tabla)


def mostrar_eliminacion(resultado, nombre, identificador):
    """Informa el resultado de un DELETE."""
    if not resultado["exito"]:
        mostrar_error(resultado)
        return
    print(
        f"\n{nombre} {identificador} eliminado correctamente "
        f"(código HTTP {resultado['codigo']}, eliminación simulada)."
    )
