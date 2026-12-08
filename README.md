# Gestor de Tareas

Aplicación web hecha con Python y Flask para administrar una lista de tareas personales. Permite ver las tareas, agregar nuevas (sin aceptar tareas vacías), marcarlas como completadas o pendientes y eliminarlas. Los datos se guardan en un archivo JSON local.

## Requisitos previos

- Git (https://git-scm.com/)
- Python 3.12 o superior (https://www.python.org/) o `uv`
- Docker Desktop instalado y abierto antes de usar Docker (https://www.docker.com/products/docker-desktop/)

Todos los comandos siguientes se ejecutan dentro de la carpeta raíz del proyecto (`gestor-tareas`).

## Instalación y ejecución local

1. Clonar el repositorio y entrar a la carpeta:

```powershell
git clone https://github.com/blanced4/gestor-tareas.git
cd gestor-tareas
```

2. Crear el entorno virtual e instalar dependencias:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Si se usa `uv` en Windows:

```powershell
uv venv --python 3.12 .venv
uv pip install --python .\.venv\Scripts\python.exe -r requirements.txt
```

3. Ejecutar la aplicación:

```powershell
.\.venv\Scripts\python.exe run.py
```

Resultado esperado: el servidor inicia en `http://127.0.0.1:5000`. Al abrir `http://localhost:5000` en el navegador aparece la pantalla de Gestor de Tareas. Se detiene con `Ctrl + C`.

## Pruebas automatizadas

Desde la carpeta `gestor-tareas`, ejecutar:

```powershell
.\.venv\Scripts\pytest.exe -v
```

Resultado esperado: se ejecutan 9 pruebas (agregar tarea válida, rechazar tareas sin nombre, cambiar de pendiente a completada, eliminar y rutas web de Flask) y todas terminan con `9 passed`.

Estas pruebas también corren automáticamente en GitHub Actions (`.github/workflows/ci.yml`) cuando se suben cambios a `main`.

## Construcción y ejecución con Docker

Con Docker Desktop abierto y el puerto 5000 libre, ejecutar desde `gestor-tareas`:

1. Construir la imagen:

```powershell
docker build -t gestor-tareas .
```

Resultado esperado: Docker descarga `python:3.12-slim`, instala las dependencias de `requirements.txt` y crea la imagen `gestor-tareas`.

2. Ejecutar el contenedor:

```powershell
docker run --rm -p 5000:5000 --name gestor-tareas-app gestor-tareas
```

Resultado esperado: Flask arranca dentro del contenedor en el puerto 5000 y la aplicación funciona entrando a `http://localhost:5000` desde el navegador. Se detiene con `Ctrl + C`.
