import json

class Task:
    def __init__(self, id , description , completed=False):
        self.id = id
        self.description = description
        self.completed = completed

    def __str__(self):
        status = "✔" if self.completed else " "
        return f"[{status}] #{self.id}: {self.description}"
    
class TaskManager:

    FILE_NAME = "tasks.json"

    def __init__(self):
        self._tasks = []
        self._next_id = 1
        self.load_tasks()
    
    def add_task(self , description ):
        self._tasks.append( Task( self._next_id , description ))
        self._next_id+=1
        print(f"Tarea {description} añadida.")
        self.save_tasks()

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
                self.save_tasks()
                return
        print(f"ERROR: Tarea no encontrada #{id}")

    def delete_task(self, id ):
        for task in self._tasks:
            if task.id == id:
                self._tasks.remove(task)
                print(f"La tarea eliminada #{id}!")
                self.save_tasks()
                return
        print(f"ERROR: Tarea no encontrada #{id}")

    def load_tasks(self):
        try:
            with open(self.FILE_NAME,"r") as file:
                data = json.load(file)
                self._tasks = [ Task(item["id"],item["description"],item["completed"]) for item in data ] 
                if self._tasks:
                    self._next_id = self._tasks[-1].id + 1
                else:
                    self.next_id = 1;

        except FileNotFoundError:
            self._tasks = []            
            print(f"Archivo {self.FILE_NAME} no encontrado!")

    def save_tasks(self):
         with open(self.FILE_NAME,"w") as file:
             json.dump( [{"id": task.id , "description" : task.description , "completed" : task.completed} for task in self._tasks ], file , indent=4 )
            
