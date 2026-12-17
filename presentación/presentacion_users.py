from auxiliares.limites import MAX_ID_USERS
from negocio import (
    actualizar_user,
    crear_user,
    eliminar_user,
    obtener_user_por_id,
    obtener_users,
)
from presentación.entradas import pedir_coordenada, pedir_email, pedir_id, pedir_texto
from presentación.salidas import (
    mostrar_eliminacion,
    mostrar_listado,
    mostrar_registro,
)

COLUMNAS = ["ID", "Nombre", "Usuario", "Correo", "Teléfono", "Sitio web", "Ciudad", "Empresa"]


def crear_fila(user):
    """Elige los campos que se muestran en el listado general."""
    return [
        user.get("id", ""),
        user.get("name", ""),
        user.get("username", ""),
        user.get("email", ""),
        user.get("phone", ""),
        user.get("website", ""),
        # address y company son diccionarios dentro del usuario
        user.get("address", {}).get("city", ""),
        user.get("company", {}).get("name", ""),
    ]


def solicitar_datos_user():
    """Pide los campos del recurso y arma el diccionario que se envía a la API."""
    return {
        "name": pedir_texto("Nombre completo: "),
        "username": pedir_texto("Nombre de usuario: "),
        "email": pedir_email("Correo: "),
        "address": {
            "street": pedir_texto("Calle: "),
            "suite": pedir_texto("Número o departamento: "),
            "city": pedir_texto("Ciudad: "),
            "zipcode": pedir_texto("Código postal: "),
            "geo": {
                "lat": pedir_coordenada("Latitud: ", 90),
                "lng": pedir_coordenada("Longitud: ", 180),
            },
        },
        "phone": pedir_texto("Teléfono: "),
        "website": pedir_texto("Sitio web: "),
        "company": {
            "name": pedir_texto("Nombre de la empresa: "),
            "catchPhrase": pedir_texto("Eslogan de la empresa: "),
            "bs": pedir_texto("Rubro de la empresa: "),
        },
    }


def ver_users():
    mostrar_listado(obtener_users(), COLUMNAS, crear_fila)


def ver_user_por_id():
    id_user = pedir_id("ID del user", MAX_ID_USERS)
    mostrar_registro(obtener_user_por_id(id_user), f"User {id_user}")


def agregar_user():
    datos = solicitar_datos_user()
    mostrar_registro(crear_user(datos), "User creado")


def modificar_user():
    id_user = pedir_id("ID del user a actualizar", MAX_ID_USERS)
    datos = solicitar_datos_user()
    mostrar_registro(actualizar_user(id_user, datos), "User actualizado")


def borrar_user():
    id_user = pedir_id("ID del user a eliminar", MAX_ID_USERS)
    mostrar_eliminacion(eliminar_user(id_user), "User", id_user)
