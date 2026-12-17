from auxiliares.limites import MAX_ID_ALBUMS, MAX_ID_USERS
from negocio import (
    actualizar_album,
    crear_album,
    eliminar_album,
    obtener_album_por_id,
    obtener_albums,
)
from presentación.entradas import pedir_id, pedir_texto
from presentación.salidas import (
    mostrar_eliminacion,
    mostrar_listado,
    mostrar_registro,
)

COLUMNAS = ["ID", "ID usuario", "Título"]


def crear_fila(album):
    """Elige los campos que se muestran en el listado general."""
    return [
        album.get("id", ""),
        album.get("userId", ""),
        album.get("title", ""),
    ]


def solicitar_datos_album():
    """Pide los campos del recurso y arma el diccionario que se envía a la API."""
    return {
        "userId": pedir_id("ID del usuario", MAX_ID_USERS),
        "title": pedir_texto("Título: "),
    }


def ver_albums():
    mostrar_listado(obtener_albums(), COLUMNAS, crear_fila)


def ver_album_por_id():
    id_album = pedir_id("ID del album", MAX_ID_ALBUMS)
    mostrar_registro(obtener_album_por_id(id_album), f"Album {id_album}")


def agregar_album():
    datos = solicitar_datos_album()
    mostrar_registro(crear_album(datos), "Album creado")


def modificar_album():
    id_album = pedir_id("ID del album a actualizar", MAX_ID_ALBUMS)
    datos = solicitar_datos_album()
    mostrar_registro(actualizar_album(id_album, datos), "Album actualizado")


def borrar_album():
    id_album = pedir_id("ID del album a eliminar", MAX_ID_ALBUMS)
    mostrar_eliminacion(eliminar_album(id_album), "Album", id_album)
