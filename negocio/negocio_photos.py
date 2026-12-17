import requests

from auxiliares.urls import URL_PHOTOS
from negocio.respuestas import TIEMPO_ESPERA, procesar_fallo, procesar_respuesta


def obtener_photos():
    """GET /photos: consulta todos los registros."""
    try:
        respuesta = requests.get(URL_PHOTOS, timeout=TIEMPO_ESPERA)
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)


def obtener_photo_por_id(id_photo):
    """GET /photos/{id}: consulta un registro."""
    try:
        respuesta = requests.get(f"{URL_PHOTOS}/{id_photo}", timeout=TIEMPO_ESPERA)
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)


def crear_photo(datos):
    """POST /photos: envía los datos de un registro nuevo."""
    try:
        respuesta = requests.post(URL_PHOTOS, json=datos, timeout=TIEMPO_ESPERA)
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)


def actualizar_photo(id_photo, datos):
    """PUT /photos/{id}: reemplaza los datos de un registro."""
    datos_completos = {"id": id_photo, **datos}
    try:
        respuesta = requests.put(
            f"{URL_PHOTOS}/{id_photo}", json=datos_completos, timeout=TIEMPO_ESPERA
        )
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)


def eliminar_photo(id_photo):
    """DELETE /photos/{id}: solicita eliminar un registro."""
    try:
        respuesta = requests.delete(f"{URL_PHOTOS}/{id_photo}", timeout=TIEMPO_ESPERA)
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)
