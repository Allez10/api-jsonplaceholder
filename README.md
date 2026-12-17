# API JSONPlaceholder

Aplicación de consola en Python que consume la API de prueba
[JSONPlaceholder](https://jsonplaceholder.typicode.com). Implementa las operaciones
GET (todos), GET por ID, POST, PUT y DELETE para `posts`, `comments`, `albums`,
`photos`, `todos` y `users`.

## Instalación y ejecución

Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

Windows:

```powershell
python -m pip install -r requirements.txt
python main.py
```

## Estructura

| Carpeta o archivo | Responsabilidad |
|---|---|
| `auxiliares/` | URLs, textos de los menús e ID máximo de cada recurso |
| `negocio/` | Solicitudes HTTP y procesamiento de las respuestas |
| `presentación/` | Menús, solicitud y validación de datos, y resultados |
| `main.py` | Inicio de la aplicación |

## Validaciones

- Los ID deben ser números enteros dentro del rango de cada recurso.
- No se aceptan campos vacíos, y se revisa el formato de correos y direcciones web.
- Los códigos 2xx se consideran exitosos; los demás se informan como error.
- Los fallos de conexión se informan sin cerrar la aplicación.

JSONPlaceholder simula POST, PUT y DELETE: responde como si los cambios se hicieran,
pero no los guarda.
