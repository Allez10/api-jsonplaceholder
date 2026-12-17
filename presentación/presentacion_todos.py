from auxiliares.limites import MAX_ID_TODOS, MAX_ID_USERS
from negocio import (
    actualizar_todo,
    crear_todo,
    eliminar_todo,
    obtener_todo_por_id,
    obtener_todos,
)
from presentación.entradas import pedir_id, pedir_si_no, pedir_texto
from presentación.salidas import (
    formatear,
    mostrar_eliminacion,
    mostrar_listado,
    mostrar_registro,
)

COLUMNAS = ["ID", "ID usuario", "Título", "Completado"]


def crear_fila(todo):
    """Elige los campos que se muestran en el listado general."""
    return [
        todo.get("id", ""),
        todo.get("userId", ""),
        todo.get("title", ""),
        formatear(todo.get("completed", "")),
    ]


def solicitar_datos_todo():
    """Pide los campos del recurso y arma el diccionario que se envía a la API."""
    return {
        "userId": pedir_id("ID del usuario", MAX_ID_USERS),
        "title": pedir_texto("Título: "),
        "completed": pedir_si_no("¿Está completado?"),
    }


def ver_todos():
    mostrar_listado(obtener_todos(), COLUMNAS, crear_fila)


def ver_todo_por_id():
    id_todo = pedir_id("ID del todo", MAX_ID_TODOS)
    mostrar_registro(obtener_todo_por_id(id_todo), f"Todo {id_todo}")


def agregar_todo():
    datos = solicitar_datos_todo()
    mostrar_registro(crear_todo(datos), "Todo creado")


def modificar_todo():
    id_todo = pedir_id("ID del todo a actualizar", MAX_ID_TODOS)
    datos = solicitar_datos_todo()
    mostrar_registro(actualizar_todo(id_todo, datos), "Todo actualizado")


def borrar_todo():
    id_todo = pedir_id("ID del todo a eliminar", MAX_ID_TODOS)
    mostrar_eliminacion(eliminar_todo(id_todo), "Todo", id_todo)
