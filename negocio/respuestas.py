import requests

# Segundos máximos de espera, para que la aplicación no quede congelada
TIEMPO_ESPERA = 10

MENSAJES_ERROR = {
    400: "La solicitud tiene datos incorrectos.",
    404: "El registro solicitado no existe.",
    500: "El servidor de la API tuvo un error interno.",
}


def procesar_respuesta(respuesta):
    """Revisa el código HTTP y entrega siempre un diccionario con el mismo formato."""
    codigo = respuesta.status_code

    if not 200 <= codigo < 300:
        mensaje = MENSAJES_ERROR.get(codigo, "La API rechazó la solicitud.")
        return {"exito": False, "codigo": codigo, "datos": None, "mensaje": mensaje}

    try:
        datos = respuesta.json()
    except requests.exceptions.JSONDecodeError:
        # Una respuesta exitosa puede venir sin contenido (por ejemplo, 204).
        # Si trae contenido pero no es JSON, no se puede usar.
        if respuesta.content:
            mensaje = "La API respondió con un formato inesperado."
            return {"exito": False, "codigo": codigo, "datos": None, "mensaje": mensaje}
        datos = {}

    return {"exito": True, "codigo": codigo, "datos": datos, "mensaje": "Operación exitosa."}


def procesar_fallo(error):
    """Convierte un fallo de conexión en un mensaje comprensible."""
    if isinstance(error, requests.exceptions.Timeout):
        mensaje = "La API tardó demasiado en responder. Intente nuevamente."
    elif isinstance(error, requests.exceptions.ConnectionError):
        mensaje = "No hay conexión con la API. Revise su conexión a internet."
    else:
        mensaje = "No fue posible completar la solicitud."
    return {"exito": False, "codigo": None, "datos": None, "mensaje": mensaje}
