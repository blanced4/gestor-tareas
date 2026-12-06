"""Aplicación web Flask para gestionar una lista de tareas personales."""

from __future__ import annotations

import os
from pathlib import Path

from flask import Flask, jsonify, redirect, render_template, request, url_for

from app.tasks import TaskManager


def create_app(storage_path: str | Path | None = None) -> Flask:
    """Crea y configura una instancia de la aplicación Flask."""
    app = Flask(__name__)

    resolved_path = (
        Path(storage_path)
        if storage_path is not None
        else Path(os.environ.get("TASKS_FILE", "data/tasks.json"))
    )
    manager = TaskManager(resolved_path)
    app.config["TASK_MANAGER"] = manager

    @app.get("/")
    def index():
        return render_template(
            "index.html",
            tasks=manager.list_tasks(),
            summary=manager.get_summary(),
            error=None,
        )

    @app.post("/tasks")
    def add_task():
        title = request.form.get("title", "")
        try:
            manager.add_task(title)
        except ValueError as exc:
            return (
                render_template(
                    "index.html",
                    tasks=manager.list_tasks(),
                    summary=manager.get_summary(),
                    error=str(exc),
                ),
                400,
            )
        return redirect(url_for("index"))

    @app.post("/tasks/<int:task_id>/toggle")
    def toggle_task(task_id: int):
        try:
            manager.toggle_task(task_id)
        except KeyError:
            return ("Tarea no encontrada", 404)
        return redirect(url_for("index"))

    @app.post("/tasks/<int:task_id>/delete")
    def delete_task(task_id: int):
        manager.delete_task(task_id)
        return redirect(url_for("index"))

    @app.get("/api/tasks")
    def api_tasks():
        return jsonify(
            {
                "tasks": manager.list_tasks(),
                "summary": manager.get_summary(),
            }
        )

    @app.get("/health")
    def health():
        return jsonify({"status": "ok"})

    return app
