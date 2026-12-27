# Día 2 – API de gestión de alumnos

## Descripción

Proyecto desarrollado durante el segundo día de formación como desarrollador Backend Python.

El objetivo es aprender los fundamentos del protocolo HTTP y la arquitectura REST mediante la creación de una API con FastAPI.

La API permite consultar, buscar, filtrar y eliminar alumnos utilizando diferentes métodos HTTP y parámetros.

## Tecnologías utilizadas

- Python 3
- FastAPI
- Uvicorn
- Pydantic
- Git y GitHub

## Funcionalidades

La API permite:

- Consultar el estado de la API.
- Listar todos los alumnos.
- Consultar un alumno por su identificador.
- Buscar alumnos por nombre.
- Filtrar alumnos por edad.
- Eliminar alumnos por su identificador.

## Endpoints disponibles

| Método | Endpoint | Descripción |
|---|---|---|
| GET | `/` | Página principal |
| GET | `/alumnos` | Listar todos los alumnos |
| GET | `/alumnos?edad=25` | Filtrar alumnos por edad |
| GET | `/alumnos/{alumno_id}` | Consultar alumno por ID |
| GET | `/alumnos/buscar?nombre=Laura` | Buscar alumno por nombre |
| DELETE | `/alumnos/{alumno_id}` | Eliminar alumno por ID |

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/Fojeama/dia-02-api-alumnos.git
```

Acceder a la carpeta:

```bash
cd dia-02-api-alumnos
```

Crear un entorno virtual:

```bash
python -m venv .venv
```

Activar el entorno virtual en Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

## Ejecución

Iniciar el servidor:

```bash
fastapi dev main.py
```

La API estará disponible en:

http://127.0.0.1:8000

Documentación interactiva de Swagger:

http://127.0.0.1:8000/docs

## Conceptos aprendidos

- Fundamentos del protocolo HTTP.
- Arquitectura REST.
- Métodos GET y DELETE, y fundamentos de POST, PUT y PATCH.
- Códigos de estado HTTP.
- Path Parameters y Query Parameters.
- Parámetros opcionales.
- Comprensión de listas en Python.
- Excepciones HTTP mediante HTTPException.
- Pruebas de endpoints con Swagger UI.

## Autor

Fojeama

Proyecto de aprendizaje de desarrollo Backend con Python y FastAPI.