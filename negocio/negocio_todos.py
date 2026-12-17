import requests

from auxiliares.urls import URL_TODOS
from negocio.respuestas import TIEMPO_ESPERA, procesar_fallo, procesar_respuesta


def obtener_todos():
    """GET /todos: consulta todos los registros."""
    try:
        respuesta = requests.get(URL_TODOS, timeout=TIEMPO_ESPERA)
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)


def obtener_todo_por_id(id_todo):
    """GET /todos/{id}: consulta un registro."""
    try:
        respuesta = requests.get(f"{URL_TODOS}/{id_todo}", timeout=TIEMPO_ESPERA)
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)


def crear_todo(datos):
    """POST /todos: envía los datos de un registro nuevo."""
    try:
        respuesta = requests.post(URL_TODOS, json=datos, timeout=TIEMPO_ESPERA)
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)


def actualizar_todo(id_todo, datos):
    """PUT /todos/{id}: reemplaza los datos de un registro."""
    datos_completos = {"id": id_todo, **datos}
    try:
        respuesta = requests.put(
            f"{URL_TODOS}/{id_todo}", json=datos_completos, timeout=TIEMPO_ESPERA
        )
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)


def eliminar_todo(id_todo):
    """DELETE /todos/{id}: solicita eliminar un registro."""
    try:
        respuesta = requests.delete(f"{URL_TODOS}/{id_todo}", timeout=TIEMPO_ESPERA)
    except requests.exceptions.RequestException as error:
        return procesar_fallo(error)
    return procesar_respuesta(respuesta)
