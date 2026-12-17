import requests

from auxiliares.urls import URL_ALBUMS
from negocio.respuestas import TIEMPO_ESPERA, procesar_fallo, procesar_respuesta


def obtener_albums():
    """GET /albums: consulta todos los registros."""
    try:
        respuesta = requests.get(URL_ALBUMS, timeout=TIEMPO_ESPERA)
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)


def obtener_album_por_id(id_album):
    """GET /albums/{id}: consulta un registro."""
    try:
        respuesta = requests.get(f"{URL_ALBUMS}/{id_album}", timeout=TIEMPO_ESPERA)
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)


def crear_album(datos):
    """POST /albums: envía los datos de un registro nuevo."""
    try:
        respuesta = requests.post(URL_ALBUMS, json=datos, timeout=TIEMPO_ESPERA)
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)


def actualizar_album(id_album, datos):
    """PUT /albums/{id}: reemplaza los datos de un registro."""
    datos_completos = {"id": id_album, **datos}
    try:
        respuesta = requests.put(
            f"{URL_ALBUMS}/{id_album}", json=datos_completos, timeout=TIEMPO_ESPERA
        )
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)


def eliminar_album(id_album):
    """DELETE /albums/{id}: solicita eliminar un registro."""
    try:
        respuesta = requests.delete(f"{URL_ALBUMS}/{id_album}", timeout=TIEMPO_ESPERA)
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)
