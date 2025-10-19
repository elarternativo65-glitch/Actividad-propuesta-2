import typer
from database import create_table, add_task, list_tasks, update_task, delete_task

app = typer.Typer(help="Aplicación To-Do List con Typer y SQLite")

@app.command()
def create(description: str):
    """Crea una nueva tarea"""
    add_task(description)
    typer.echo(f"✅ Tarea creada: {description}")

@app.command()
def list():
    """Lista todas las tareas"""
    tasks = list_tasks()
    if not tasks:
        typer.echo("📭 No hay tareas registradas.")
    else:
        typer.echo("📋 Tareas:")
        for task in tasks:
            typer.echo(f"🆔 {task[0]} | {task[1]} | Estado: {task[2]}")

@app.command()
def update(id: int, description: str = typer.Option(None), status: str = typer.Option(None)):
    """Actualiza una tarea por ID"""
    if not description and not status:
        typer.echo("⚠️ Debes indicar al menos un campo a actualizar (--description o --status).")
        raise typer.Exit()

    update_task(id, description, status)
    typer.echo(f"🔄 Tarea con ID {id} actualizada correctamente.")

@app.command()
def delete(id: int):
    """Elimina una tarea por ID"""
    confirm = typer.confirm(f"¿Seguro que deseas eliminar la tarea con ID {id}?")
    if not confirm:
        typer.echo("❌ Eliminación cancelada.")
        raise typer.Exit()

    delete_task(id)
    typer.echo(f"🗑️ Tarea con ID {id} eliminada correctamente.")

if __name__ == "__main__":
    create_table()
    app()
