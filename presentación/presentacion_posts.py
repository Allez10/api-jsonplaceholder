from auxiliares.limites import MAX_ID_POSTS, MAX_ID_USERS
from negocio import (
    actualizar_post,
    crear_post,
    eliminar_post,
    obtener_post_por_id,
    obtener_posts,
)
from presentación.entradas import pedir_id, pedir_texto
from presentación.salidas import (
    mostrar_eliminacion,
    mostrar_listado,
    mostrar_registro,
)

COLUMNAS = ["ID", "ID usuario", "Título", "Contenido"]


def crear_fila(post):
    """Elige los campos que se muestran en el listado general."""
    return [
        post.get("id", ""),
        post.get("userId", ""),
        post.get("title", ""),
        post.get("body", ""),
    ]


def solicitar_datos_post():
    """Pide los campos del recurso y arma el diccionario que se envía a la API."""
    return {
        "userId": pedir_id("ID del usuario", MAX_ID_USERS),
        "title": pedir_texto("Título: "),
        "body": pedir_texto("Contenido: "),
    }


def ver_posts():
    mostrar_listado(obtener_posts(), COLUMNAS, crear_fila)


def ver_post_por_id():
    id_post = pedir_id("ID del post", MAX_ID_POSTS)
    mostrar_registro(obtener_post_por_id(id_post), f"Post {id_post}")


def agregar_post():
    datos = solicitar_datos_post()
    mostrar_registro(crear_post(datos), "Post creado")


def modificar_post():
    id_post = pedir_id("ID del post a actualizar", MAX_ID_POSTS)
    datos = solicitar_datos_post()
    mostrar_registro(actualizar_post(id_post, datos), "Post actualizado")


def borrar_post():
    id_post = pedir_id("ID del post a eliminar", MAX_ID_POSTS)
    mostrar_eliminacion(eliminar_post(id_post), "Post", id_post)
