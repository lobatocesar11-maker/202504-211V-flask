# 202504-211V-flask

1. clonar el repositorio

```bash
git clone https://github.com/jorgeav527/202504-211V-flask.git
cd 202504-211V-flask/
```

2. Instalar uv

```bash
uv sync
uv run flask --app app/main.py run --debug
```

## Estructura del proyecto

- `app/routes`: rutas y blueprints de la aplicacion.
- `app/models`: consultas y operaciones de base de datos.
- `app/templates`: vistas HTML.
- `app/utils`: funciones auxiliares reutilizables.
- `app/database.py`: conexion e inicializacion de SQLite.

## Endpoints de usuarios

| Metodo | Endpoint | Descripcion |
| --- | --- | --- |
| GET | `/users` | Lista todos los usuarios. |
| GET | `/users/<id>` | Obtiene un usuario por ID. |
| POST | `/users` | Crea un usuario desde JSON. |
| PUT | `/users/<id>` | Actualiza un usuario desde JSON. |
| DELETE | `/users/<id>` | Elimina un usuario. |

Ejemplo para crear un usuario:

```bash
curl -X POST http://127.0.0.1:5000/users \
  -H "Content-Type: application/json" \
  -d "{\"username\":\"cesar\",\"email\":\"cesar@example.com\",\"password\":\"123456\"}"
```
