"""Lógica de negocio y persistencia local para la lista de tareas."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class TaskManager:
    """Administra las tareas personales guardándolas en un archivo JSON local."""

    def __init__(self, storage_path: str | Path) -> None:
        self.storage_path = Path(storage_path)

    def _load(self) -> list[dict[str, Any]]:
        if not self.storage_path.exists():
            return []
        try:
            content = self.storage_path.read_text(encoding="utf-8")
            data = json.loads(content)
            return data if isinstance(data, list) else []
        except (json.JSONDecodeError, OSError):
            return []

    def _save(self, tasks: list[dict[str, Any]]) -> None:
        self.storage_path.parent.mkdir(parents=True, exist_ok=True)
        self.storage_path.write_text(
            json.dumps(tasks, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def list_tasks(self) -> list[dict[str, Any]]:
        """Devuelve todas las tareas registradas."""
        return self._load()

    def add_task(self, title: str) -> dict[str, Any]:
        """Agrega una tarea nueva después de validar que tenga un nombre válido."""
        clean_title = (title or "").strip()
        if not clean_title:
            raise ValueError("El nombre de la tarea no puede estar vacío.")

        tasks = self._load()
        next_id = max((task["id"] for task in tasks), default=0) + 1
        new_task = {
            "id": next_id,
            "title": clean_title,
            "completed": False,
        }
        tasks.append(new_task)
        self._save(tasks)
        return new_task

    def toggle_task(self, task_id: int) -> dict[str, Any]:
        """Cambia el estado de una tarea entre pendiente y completada."""
        tasks = self._load()
        for task in tasks:
            if task["id"] == task_id:
                task["completed"] = not task["completed"]
                self._save(tasks)
                return task
        raise KeyError(f"No se encontró la tarea con id {task_id}.")

    def delete_task(self, task_id: int) -> bool:
        """Elimina una tarea por su id. Devuelve True si existía."""
        tasks = self._load()
        updated = [task for task in tasks if task["id"] != task_id]
        if len(updated) == len(tasks):
            return False
        self._save(updated)
        return True

    def get_summary(self) -> dict[str, int]:
        """Calcula el total de tareas, pendientes y completadas."""
        tasks = self._load()
        completed = sum(1 for task in tasks if task["completed"])
        return {
            "total": len(tasks),
            "completed": completed,
            "pending": len(tasks) - completed,
        }
