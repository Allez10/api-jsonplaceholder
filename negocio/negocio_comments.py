import requests

from auxiliares.urls import URL_COMMENTS
from negocio.respuestas import TIEMPO_ESPERA, procesar_fallo, procesar_respuesta


def obtener_comments():
    """GET /comments: consulta todos los registros."""
    try:
        respuesta = requests.get(URL_COMMENTS, timeout=TIEMPO_ESPERA)
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)


def obtener_comment_por_id(id_comment):
    """GET /comments/{id}: consulta un registro."""
    try:
        respuesta = requests.get(f"{URL_COMMENTS}/{id_comment}", timeout=TIEMPO_ESPERA)
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)


def crear_comment(datos):
    """POST /comments: envía los datos de un registro nuevo."""
    try:
        respuesta = requests.post(URL_COMMENTS, json=datos, timeout=TIEMPO_ESPERA)
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)


def actualizar_comment(id_comment, datos):
    """PUT /comments/{id}: reemplaza los datos de un registro."""
    datos_completos = {"id": id_comment, **datos}
    try:
        respuesta = requests.put(
            f"{URL_COMMENTS}/{id_comment}", json=datos_completos, timeout=TIEMPO_ESPERA
        )
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)


def eliminar_comment(id_comment):
    """DELETE /comments/{id}: solicita eliminar un registro."""
    try:
        respuesta = requests.delete(f"{URL_COMMENTS}/{id_comment}", timeout=TIEMPO_ESPERA)
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)
