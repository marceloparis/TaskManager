class Task:
    def __init__(self, id , descripcion , completed=False):
        self.id = id
        self.descripcion = descripcion
        self.completed = completed

    def __str__(self):
        status = "✔" if self.completed else " "
        return f"[{status}] #{self.id}: {self.descripcion}"
    
class TaskManager:
    def __init__(self):
        self._tasks = []
        self._next_id = 1
    
    def add_task(self , descripcion ):
        self._tasks.append( Task( self._next_id , descripcion ))
        self._next_id+=1
        print(f"Tarea {descripcion} añadida.")

    def list_tasks(self):
        if not self._tasks:
            print("No hay tareas en la lista de tareas")
        else:
            for task in self._tasks:
                print(task)

    def complete_task(self , id ):
        for task in self._tasks:
            if task.id == id:
                task.completed = True
                print(f"La tarea completada {task}!")
                return
        print(f"ERROR: Tarea no encontrada #{id}")

    def delete_task(self, id ):
        for task in self._tasks:
            if task.id == id:
                self._task.remove(task)
                print(f"La tarea eliminada #{id}!")
                return
        print(f"ERROR: Tarea no encontrada #{id}")
            
