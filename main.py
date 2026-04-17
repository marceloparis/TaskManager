from task_manager import TaskManager
from ai_service import create_simple_tasks

def print_menu():
    print("\n-- Gestor de Tareas --")
    print("1. Añadir Tarea")
    print("2. Añadir Tarea Compleja")
    print("3. Listar Tareas")
    print("4. Completar Tarea")
    print("5. Eliminar Tarea")
    print("6. Salir")

def main():

    manager = TaskManager()

    while (True):

        print_menu()

        try:

            choice = input( "Elige una opcion ")

            if choice == "1":
                description = input ("Descripción de Tarea: ")
                manager.add_task(description)

            elif choice == "2":
                description = input ("Descripción de Tarea Compleja: ")
                subtasks = create_simple_tasks(description)
                for subtask in subtasks:
                    if not subtask.startswith("Error:"):
                        manager.add_task(subtask)
                    else:
                        print(subtask)
                        break

            elif choice == "3":
                manager.list_tasks()
                
            elif choice == "4":
                id = int(input ("Ingrese id de la tarea a completar: "))
                manager.complete_task(id)

            elif choice == "5":
                id = int(input ("Ingrese id de la tarea a eliminar: "))
                manager.delete_task(id)

            elif choice == "6":
                print("Saliendo")
                break
            else:
                print("Opción no válida. Seleccione otra.")
        except ValueError:
            print("La opción no es válida!")

if __name__ == "__main__":
    main()