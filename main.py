from fastapi import FastAPI, HTTPException

app = FastAPI(
    title = "API de gestión de Alumnos",
    description = "Práctica de HTTP y REST",
    version = "1.0.0"
)

alumnos = [
    {"id": 1, "nombre": "Carlos", "edad": 28},
    {"id": 2, "nombre": "Laura", "edad": 25},
    {"id": 3, "nombre": "Miguel", "edad": 32}
]

# Endpoint 1: Página principal
@app.get("/")
def inicio():
    return{"mensaje": "API de alumnos funcionando"}

# Endpoint 2: Listar alumnos ( Comentada para usar el Endpoint 5 )
#@app.get("/alumnos")
#def listar_alumnos():
#    return alumnos

# Endpoint 4: Consultar por nombre
@app.get("/alumnos/buscar")
def buscar(nombre: str):
    for alumno in alumnos:
        if alumno["nombre"] == nombre:
            return alumno
    
    raise HTTPException(
        status_code = 404,
        detail = "Alumno no encontrado por nombre"
    )

# Endpoint 3: Consultar un alumno
@app.get("/alumnos/{alumno_id}")
def obtener_alumno(alumno_id: int):
    for alumno in alumnos:
        if alumno["id"] == alumno_id:
            return alumno
    
    raise HTTPException(
        status_code = 404,
        detail = "Alumno no encontrado"
    )

# Endpoint 5: Consultar por edad
@app.get("/alumnos")
def listar_alumnos(edad: int | None = None):
    if edad is None:
        return alumnos
    
    return [
        alumno
        for alumno in alumnos
        if alumno["edad"] == edad
    ]

# Endpoint 6: Eliminar un alumno por id
@app.delete("/alumnos/{alumno_id}")
def eliminar_alumno(alumno_id: int):
    for alumno in alumnos:
        if alumno["id"] == alumno_id:
            alumnos.remove(alumno)
            return "Eliminado correctamente"
        
    raise HTTPException(
        status_code = 404,
        detail = "Alumno no eliminado por no encontrarse"
    )