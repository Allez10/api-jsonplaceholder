from auxiliares.limites import MAX_ID_ALBUMS, MAX_ID_PHOTOS
from negocio import (
    actualizar_photo,
    crear_photo,
    eliminar_photo,
    obtener_photo_por_id,
    obtener_photos,
)
from presentación.entradas import pedir_id, pedir_texto, pedir_url
from presentación.salidas import (
    mostrar_eliminacion,
    mostrar_listado,
    mostrar_registro,
)

COLUMNAS = ["ID", "ID album", "Título", "URL", "Miniatura"]


def crear_fila(photo):
    """Elige los campos que se muestran en el listado general."""
    return [
        photo.get("id", ""),
        photo.get("albumId", ""),
        photo.get("title", ""),
        photo.get("url", ""),
        photo.get("thumbnailUrl", ""),
    ]


def solicitar_datos_photo():
    """Pide los campos del recurso y arma el diccionario que se envía a la API."""
    return {
        "albumId": pedir_id("ID del album", MAX_ID_ALBUMS),
        "title": pedir_texto("Título: "),
        "url": pedir_url("URL de la foto: "),
        "thumbnailUrl": pedir_url("URL de la miniatura: "),
    }


def ver_photos():
    mostrar_listado(obtener_photos(), COLUMNAS, crear_fila)


def ver_photo_por_id():
    id_photo = pedir_id("ID del photo", MAX_ID_PHOTOS)
    mostrar_registro(obtener_photo_por_id(id_photo), f"Photo {id_photo}")


def agregar_photo():
    datos = solicitar_datos_photo()
    mostrar_registro(crear_photo(datos), "Photo creado")


def modificar_photo():
    id_photo = pedir_id("ID del photo a actualizar", MAX_ID_PHOTOS)
    datos = solicitar_datos_photo()
    mostrar_registro(actualizar_photo(id_photo, datos), "Photo actualizado")


def borrar_photo():
    id_photo = pedir_id("ID del photo a eliminar", MAX_ID_PHOTOS)
    mostrar_eliminacion(eliminar_photo(id_photo), "Photo", id_photo)
