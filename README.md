# Gestor de Tareas

Aplicación web sencilla desarrollada con **Python** y **Flask** para administrar tareas personales. Permite visualizar tareas existentes, agregar nuevas tareas (validando que no estén vacías), marcarlas como completadas o pendientes y eliminarlas, guardando los datos en un archivo JSON local sin necesidad de base de datos.

Este proyecto integra el flujo completo de desarrollo de software:
- Control de versiones con **Git** y repositorio en **GitHub**.
- **Pruebas automatizadas** con `pytest`.
- Integración continua (**CI**) con **GitHub Actions**.
- Empaquetado y ejecución reproducible dentro de un contenedor **Docker**.

---

## Estructura del proyecto

```text
gestor-tareas/
├── .github/
│   └── workflows/
│       └── ci.yml           # Flujo de GitHub Actions que ejecuta pytest
├── app/
│   ├── __init__.py          # Aplicación Flask y rutas web/API
│   ├── tasks.py             # Lógica de negocio y persistencia en JSON
│   ├── static/
│   │   └── style.css        # Estilos de la interfaz web
│   └── templates/
│       └── index.html       # Plantilla HTML principal
├── tests/
│   └── test_tasks.py        # Pruebas unitarias y de rutas web (pytest)
├── .dockerignore            # Archivos excluidos al construir la imagen Docker
├── .gitignore               # Archivos excluidos del repositorio Git
├── Dockerfile               # Receta para construir la imagen Docker
├── pytest.ini               # Configuración de pytest
├── requirements.txt         # Dependencias del proyecto (Flask y pytest)
├── run.py                   # Punto de entrada para iniciar el servidor
└── README.md                # Documentación e instrucciones paso a paso
```

---

## Requisitos previos

Antes de empezar, asegúrate de contar con las siguientes herramientas:

1. **Git** — Para clonar el repositorio (`git --version`). Si no lo tienes, instálalo desde [git-scm.com](https://git-scm.com/).
2. **Python 3.12 o superior** (o `uv`) — Para ejecutar la app y pruebas localmente (`python --version`). Si no lo tienes, descárgalo desde [python.org](https://www.python.org/) marcando la opción *Add Python to PATH*.
3. **Docker Desktop** — Para construir y ejecutar el contenedor (`docker --version`). Si no lo tienes, instálalo desde [docker.com](https://www.docker.com/products/docker-desktop/) y **ábrelo antes de ejecutar comandos de Docker** (debe indicar que el motor Docker está activo / *Engine running*).

> **Carpeta de trabajo:** Todos los comandos siguientes deben ejecutarse dentro de la carpeta raíz del proyecto (`gestor-tareas`).

---

## 1. Clonar el repositorio y preparar el entorno local

Abre una terminal (PowerShell en Windows o Bash en macOS/Linux) y ejecuta:

```powershell
git clone <URL_DE_TU_REPOSITORIO_EN_GITHUB>
cd gestor-tareas
```

Crea y activa un entorno virtual, e instala las dependencias:

### Opción A: Con Python estándar (`venv` + `pip`)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

*(En macOS/Linux, activa con `source .venv/bin/activate`.)*

### Opción B: Con `uv` (alternativa rápida en Windows)

```powershell
uv venv --python 3.12 .venv
uv pip install --python .\.venv\Scripts\python.exe -r requirements.txt
```

**Resultado esperado:** Se crea la carpeta `.venv` y se instalan `Flask==3.1.0`, `pytest==8.3.5` y sus dependencias sin errores.

---

## 2. Ejecutar la aplicación localmente

Desde la carpeta `gestor-tareas`:

```powershell
.\.venv\Scripts\python.exe run.py
```

*(Si tienes el entorno virtual activado, basta con ejecutar `python run.py`.)*

**Resultado esperado:**
- En la terminal aparece el servidor escuchando en `http://127.0.0.1:5000` (y `http://0.0.0.0:5000`).
- Al abrir `http://localhost:5000` en el navegador se muestra la pantalla **Gestor de Tareas**.
- Puedes agregar una tarea, intentar agregar una vacía (verás el mensaje de validación `"El nombre de la tarea no puede estar vacío."`), marcarla como completada (`✓`) y eliminarla.
- Para detener el servidor, presiona `Ctrl + C`.

---

## 3. Ejecutar las pruebas automatizadas

Desde la carpeta `gestor-tareas`:

```powershell
.\.venv\Scripts\pytest.exe -v
```

*(Si el entorno virtual está activado, basta con ejecutar `pytest -v`.)*

**Qué comprueban las pruebas (`tests/test_tasks.py`):**
- Agregar una tarea válida y verificar que inicia como pendiente.
- Rechazar tareas vacías o compuestas únicamente por espacios.
- Cambiar una tarea de pendiente a completada y de vuelta a pendiente.
- Eliminar una tarea existente y manejar un ID inexistente.
- Probar las rutas HTTP de Flask (`GET /`, `POST /tasks`, `POST /tasks/<id>/toggle` y `GET /api/tasks`).

**Resultado esperado:** Una salida similar a:

```text
tests/test_tasks.py::test_agregar_tarea_valida PASSED
tests/test_tasks.py::test_rechazar_tarea_sin_nombre[] PASSED
tests/test_tasks.py::test_rechazar_tarea_sin_nombre[   ] PASSED
tests/test_tasks.py::test_rechazar_tarea_sin_nombre[\n\t] PASSED
tests/test_tasks.py::test_cambiar_tarea_de_pendiente_a_completada PASSED
tests/test_tasks.py::test_eliminar_tarea PASSED
tests/test_tasks.py::test_ruta_web_agregar_y_mostrar_tarea PASSED
tests/test_tasks.py::test_ruta_web_rechaza_tarea_vacia PASSED
tests/test_tasks.py::test_ruta_web_marcar_completada_y_api PASSED

============================== 9 passed ==============================
```

---

## 4. Automatización con GitHub Actions

El archivo `.github/workflows/ci.yml` ejecuta automáticamente todas las pruebas en un entorno Linux limpio (`ubuntu-latest` con Python 3.12) cada vez que se hace `push` o se abre un `pull_request` hacia la rama `main`.

Puedes ver el resultado en GitHub dentro de la pestaña **Actions** del repositorio (el flujo **Pruebas Automatizadas (CI)** debe aparecer con palomita verde).

---

## 5. Construir y ejecutar con Docker

Asegúrate primero de tener **Docker Desktop abierto y en ejecución**, y de que ningún servidor local esté ocupando el puerto `5000`.

Desde la carpeta raíz `gestor-tareas`:

### Construir la imagen Docker

```powershell
docker build -t gestor-tareas .
```

**Resultado esperado:** Docker descarga la imagen base `python:3.12-slim`, instala las dependencias de `requirements.txt`, copia la aplicación y finaliza creando la imagen `gestor-tareas`.

### Ejecutar el contenedor

```powershell
docker run --rm -p 5000:5000 --name gestor-tareas-app gestor-tareas
```

**Resultado esperado:**
- El contenedor inicia y muestra el log de Flask ejecutándose en el puerto `5000`.
- Al abrir `http://localhost:5000` en el navegador, la aplicación **Gestor de Tareas** responde desde el contenedor Docker.
- También puedes verificar la salud del servicio en `http://localhost:5000/health`, que responde `{"status": "ok"}`.
- Para detener y eliminar el contenedor, presiona `Ctrl + C` (o ejecuta `docker stop gestor-tareas-app` desde otra terminal).
