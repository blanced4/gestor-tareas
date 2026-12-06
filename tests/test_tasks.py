"""Pruebas automatizadas para la lógica y rutas web del Gestor de Tareas."""

from pathlib import Path

import pytest

from app import create_app
from app.tasks import TaskManager


@pytest.fixture
def manager(tmp_path: Path) -> TaskManager:
    """Crea un TaskManager aislado usando un archivo temporal."""
    return TaskManager(tmp_path / "tasks.json")


@pytest.fixture
def client(tmp_path: Path):
    """Crea un cliente HTTP de prueba para la aplicación Flask."""
    app = create_app(storage_path=tmp_path / "tasks.json")
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client


def test_agregar_tarea_valida(manager: TaskManager) -> None:
    """Comprueba que una tarea con nombre válido se agrega como pendiente."""
    task = manager.add_task("Estudiar Git y Docker")

    assert task["id"] == 1
    assert task["title"] == "Estudiar Git y Docker"
    assert task["completed"] is False
    assert len(manager.list_tasks()) == 1


@pytest.mark.parametrize("invalid_title", ["", "   ", "\n\t"])
def test_rechazar_tarea_sin_nombre(manager: TaskManager, invalid_title: str) -> None:
    """Comprueba que una tarea vacía o solo con espacios no se registra."""
    with pytest.raises(ValueError, match="no puede estar vacío"):
        manager.add_task(invalid_title)

    assert manager.list_tasks() == []


def test_cambiar_tarea_de_pendiente_a_completada(manager: TaskManager) -> None:
    """Comprueba que una tarea cambia correctamente de pendiente a completada."""
    task = manager.add_task("Configurar GitHub Actions")
    assert task["completed"] is False

    updated = manager.toggle_task(task["id"])
    assert updated["completed"] is True

    reverted = manager.toggle_task(task["id"])
    assert reverted["completed"] is False


def test_eliminar_tarea(manager: TaskManager) -> None:
    """Comprueba que una tarea existente se puede eliminar."""
    task = manager.add_task("Tarea temporal")
    assert manager.delete_task(task["id"]) is True
    assert manager.list_tasks() == []
    assert manager.delete_task(999) is False


def test_ruta_web_agregar_y_mostrar_tarea(client) -> None:
    """Verifica el flujo web completo: agregar una tarea y verla en la página."""
    response = client.post(
        "/tasks",
        data={"title": "Preparar presentación final"},
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert "Preparar presentación final" in response.get_data(as_text=True)


def test_ruta_web_rechaza_tarea_vacia(client) -> None:
    """Verifica que enviar el formulario vacío devuelve error 400 y mensaje."""
    response = client.post("/tasks", data={"title": "   "})

    assert response.status_code == 400
    assert "El nombre de la tarea no puede estar vacío." in response.get_data(as_text=True)


def test_ruta_web_marcar_completada_y_api(client) -> None:
    """Verifica marcar completada desde la ruta web y consultar el resumen API."""
    client.post("/tasks", data={"title": "Probar contenedor Docker"})
    toggle_resp = client.post("/tasks/1/toggle", follow_redirects=True)
    assert toggle_resp.status_code == 200

    api_resp = client.get("/api/tasks")
    assert api_resp.status_code == 200
    payload = api_resp.get_json()
    assert payload["summary"] == {"total": 1, "completed": 1, "pending": 0}
    assert payload["tasks"][0]["completed"] is True
