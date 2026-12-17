from auxiliares.menus import OPCIONES_CRUD, OPCIONES_PRINCIPAL
from presentación.entradas import pedir_entero
from presentación.presentacion_albums import (
    agregar_album,
    borrar_album,
    modificar_album,
    ver_album_por_id,
    ver_albums,
)
from presentación.presentacion_comments import (
    agregar_comment,
    borrar_comment,
    modificar_comment,
    ver_comment_por_id,
    ver_comments,
)
from presentación.presentacion_photos import (
    agregar_photo,
    borrar_photo,
    modificar_photo,
    ver_photo_por_id,
    ver_photos,
)
from presentación.presentacion_posts import (
    agregar_post,
    borrar_post,
    modificar_post,
    ver_post_por_id,
    ver_posts,
)
from presentación.presentacion_todos import (
    agregar_todo,
    borrar_todo,
    modificar_todo,
    ver_todo_por_id,
    ver_todos,
)
from presentación.presentacion_users import (
    agregar_user,
    borrar_user,
    modificar_user,
    ver_user_por_id,
    ver_users,
)


def ejecutar_submenu(plural, singular, acciones):
    """Muestra el submenú CRUD y ejecuta la función elegida hasta que se regrese."""
    while True:
        print(f"\n===== Menú {plural} =====")
        for numero, texto in OPCIONES_CRUD.items():
            print(f"{numero}. {texto.format(plural=plural, singular=singular)}")

        opcion = pedir_entero("Seleccione una opción: ", 1, len(OPCIONES_CRUD))
        if opcion == 6:
            return
        acciones[opcion]()


def menu_posts():
    ejecutar_submenu("posts", "post", {
        1: ver_posts,
        2: ver_post_por_id,
        3: agregar_post,
        4: modificar_post,
        5: borrar_post,
    })


def menu_comments():
    ejecutar_submenu("comments", "comment", {
        1: ver_comments,
        2: ver_comment_por_id,
        3: agregar_comment,
        4: modificar_comment,
        5: borrar_comment,
    })


def menu_albums():
    ejecutar_submenu("albums", "album", {
        1: ver_albums,
        2: ver_album_por_id,
        3: agregar_album,
        4: modificar_album,
        5: borrar_album,
    })


def menu_photos():
    ejecutar_submenu("photos", "photo", {
        1: ver_photos,
        2: ver_photo_por_id,
        3: agregar_photo,
        4: modificar_photo,
        5: borrar_photo,
    })


def menu_todos():
    ejecutar_submenu("todos", "todo", {
        1: ver_todos,
        2: ver_todo_por_id,
        3: agregar_todo,
        4: modificar_todo,
        5: borrar_todo,
    })


def menu_users():
    ejecutar_submenu("users", "user", {
        1: ver_users,
        2: ver_user_por_id,
        3: agregar_user,
        4: modificar_user,
        5: borrar_user,
    })


def menu_principal():
    """Muestra los recursos y abre el submenú del que se elija."""
    submenus = {
        1: menu_posts,
        2: menu_comments,
        3: menu_albums,
        4: menu_photos,
        5: menu_todos,
        6: menu_users,
    }
    while True:
        print("\n===== API JSONPlaceholder =====")
        for numero, texto in OPCIONES_PRINCIPAL.items():
            print(f"{numero}. {texto}")

        opcion = pedir_entero("Seleccione una opción: ", 1, len(OPCIONES_PRINCIPAL))
        if opcion == 7:
            print("Hasta luego.")
            return
        submenus[opcion]()
