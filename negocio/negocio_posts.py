import requests

from auxiliares.urls import URL_POSTS
from negocio.respuestas import TIEMPO_ESPERA, procesar_fallo, procesar_respuesta


def obtener_posts():
    """GET /posts: consulta todos los registros."""
    try:
        respuesta = requests.get(URL_POSTS, timeout=TIEMPO_ESPERA)
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)


def obtener_post_por_id(id_post):
    """GET /posts/{id}: consulta un registro."""
    try:
        respuesta = requests.get(f"{URL_POSTS}/{id_post}", timeout=TIEMPO_ESPERA)
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)


def crear_post(datos):
    """POST /posts: envía los datos de un registro nuevo."""
    try:
        respuesta = requests.post(URL_POSTS, json=datos, timeout=TIEMPO_ESPERA)
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)


def actualizar_post(id_post, datos):
    """PUT /posts/{id}: reemplaza los datos de un registro."""
    datos_completos = {"id": id_post, **datos}
    try:
        respuesta = requests.put(
            f"{URL_POSTS}/{id_post}", json=datos_completos, timeout=TIEMPO_ESPERA
        )
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)


def eliminar_post(id_post):
    """DELETE /posts/{id}: solicita eliminar un registro."""
    try:
        respuesta = requests.delete(f"{URL_POSTS}/{id_post}", timeout=TIEMPO_ESPERA)
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)
