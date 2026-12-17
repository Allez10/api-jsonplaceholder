import requests

from auxiliares.urls import URL_USERS
from negocio.respuestas import TIEMPO_ESPERA, procesar_fallo, procesar_respuesta


def obtener_users():
    """GET /users: consulta todos los registros."""
    try:
        respuesta = requests.get(URL_USERS, timeout=TIEMPO_ESPERA)
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)


def obtener_user_por_id(id_user):
    """GET /users/{id}: consulta un registro."""
    try:
        respuesta = requests.get(f"{URL_USERS}/{id_user}", timeout=TIEMPO_ESPERA)
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)


def crear_user(datos):
    """POST /users: envía los datos de un registro nuevo."""
    try:
        respuesta = requests.post(URL_USERS, json=datos, timeout=TIEMPO_ESPERA)
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)


def actualizar_user(id_user, datos):
    """PUT /users/{id}: reemplaza los datos de un registro."""
    datos_completos = {"id": id_user, **datos}
    try:
        respuesta = requests.put(
            f"{URL_USERS}/{id_user}", json=datos_completos, timeout=TIEMPO_ESPERA
        )
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)


def eliminar_user(id_user):
    """DELETE /users/{id}: solicita eliminar un registro."""
    try:
        respuesta = requests.delete(f"{URL_USERS}/{id_user}", timeout=TIEMPO_ESPERA)
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)
