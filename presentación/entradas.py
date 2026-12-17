import re


def pedir_texto(mensaje):
    """Repite la pregunta hasta recibir un texto que no esté vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("  El dato no puede quedar vacío.")


def pedir_entero(mensaje, minimo, maximo):
    """Repite la pregunta hasta recibir un número entero dentro del rango."""
    while True:
        texto = pedir_texto(mensaje)
        try:
            numero = int(texto)
        except ValueError:
            print("  Debe ingresar un número entero.")
            continue
        if minimo <= numero <= maximo:
            return numero
        print(f"  El número debe estar entre {minimo} y {maximo}.")


def pedir_id(nombre, maximo):
    """Pide un identificador válido, entre 1 y el máximo del recurso."""
    return pedir_entero(f"{nombre} (1 a {maximo}): ", 1, maximo)


def pedir_coordenada(mensaje, limite):
    """Pide una coordenada. La API las maneja como texto, por eso retorna str."""
    while True:
        texto = pedir_texto(mensaje)
        try:
            numero = float(texto)
        except ValueError:
            print("  Debe ingresar un número, por ejemplo -38.73.")
            continue
        if -limite <= numero <= limite:
            return str(numero)
        print(f"  El valor debe estar entre -{limite} y {limite}.")


def pedir_email(mensaje):
    """Pide un correo con el formato nombre@dominio.algo."""
    while True:
        email = pedir_texto(mensaje)
        if re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            return email
        print("  Correo no válido. Ejemplo: nombre@correo.cl")


def pedir_url(mensaje):
    """Pide una dirección web que comience con http:// o https://."""
    while True:
        url = pedir_texto(mensaje)
        if re.fullmatch(r"https?://\S+", url):
            return url
        print("  Dirección no válida. Debe comenzar con http:// o https://")


def pedir_si_no(mensaje):
    """Pide s o n, y lo convierte en un booleano."""
    while True:
        respuesta = pedir_texto(f"{mensaje} (s/n): ").lower()
        if respuesta in ("s", "si", "sí"):
            return True
        if respuesta in ("n", "no"):
            return False
        print("  Responda con s o n.")
