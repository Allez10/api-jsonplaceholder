from auxiliares.limites import MAX_ID_COMMENTS, MAX_ID_POSTS
from negocio import (
    actualizar_comment,
    crear_comment,
    eliminar_comment,
    obtener_comment_por_id,
    obtener_comments,
)
from presentación.entradas import pedir_email, pedir_id, pedir_texto
from presentación.salidas import (
    mostrar_eliminacion,
    mostrar_listado,
    mostrar_registro,
)

COLUMNAS = ["ID", "ID post", "Nombre", "Correo", "Comentario"]


def crear_fila(comment):
    """Elige los campos que se muestran en el listado general."""
    return [
        comment.get("id", ""),
        comment.get("postId", ""),
        comment.get("name", ""),
        comment.get("email", ""),
        comment.get("body", ""),
    ]


def solicitar_datos_comment():
    """Pide los campos del recurso y arma el diccionario que se envía a la API."""
    return {
        "postId": pedir_id("ID del post comentado", MAX_ID_POSTS),
        "name": pedir_texto("Nombre: "),
        "email": pedir_email("Correo: "),
        "body": pedir_texto("Comentario: "),
    }


def ver_comments():
    mostrar_listado(obtener_comments(), COLUMNAS, crear_fila)


def ver_comment_por_id():
    id_comment = pedir_id("ID del comment", MAX_ID_COMMENTS)
    mostrar_registro(obtener_comment_por_id(id_comment), f"Comment {id_comment}")


def agregar_comment():
    datos = solicitar_datos_comment()
    mostrar_registro(crear_comment(datos), "Comment creado")


def modificar_comment():
    id_comment = pedir_id("ID del comment a actualizar", MAX_ID_COMMENTS)
    datos = solicitar_datos_comment()
    mostrar_registro(actualizar_comment(id_comment, datos), "Comment actualizado")


def borrar_comment():
    id_comment = pedir_id("ID del comment a eliminar", MAX_ID_COMMENTS)
    mostrar_eliminacion(eliminar_comment(id_comment), "Comment", id_comment)
