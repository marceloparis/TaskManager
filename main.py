from task_manager import TaskManager

def print_menu():
    print("\n-- Gestor de Tareas --")
    print("1. Añadir Tarea")
    print("2. Listar Tareas")
    print("3. Completar Tarea")
    print("4. Eliminar Tarea")
    print("5. Salir")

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
                manager.list_tasks()
                
            elif choice == "3":
                id = int(input ("Ingrese id de la tarea a completar: "))
                manager.complete_task(id)

            elif choice == "4":
                id = int(input ("Ingrese id de la tarea a eliminar: "))
                manager.delete_task(id)

            elif choice == "5":
                print("Saliendo")
                break
            else:
                print("Opción no válida. Seleccione otra.")
        except ValueError:
            print("La opción no es válida!")

if __name__ == "__main__":
    main()