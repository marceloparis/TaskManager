# TaskManager

## Descripción

TaskManager es una aplicación de línea de comandos (CLI) escrita en Python que permite gestionar tareas de manera sencilla. Incluye funcionalidades para añadir, listar, completar y eliminar tareas. Además, integra un servicio de IA (usando OpenAI) para desglosar tareas complejas en subtareas simples y accionables.

El proyecto está diseñado como un ejercicio práctico para aprender desarrollo con IA, combinando gestión de tareas básica con integración de APIs de IA.

## Características

- **Añadir tareas simples**: Agrega tareas con una descripción básica.
- **Añadir tareas complejas**: Usa IA para dividir una tarea compleja en 3-5 subtareas simples.
- **Listar tareas**: Muestra todas las tareas con su estado (completada o pendiente).
- **Completar tareas**: Marca una tarea como completada por ID.
- **Eliminar tareas**: Elimina una tarea por ID.
- **Persistencia**: Las tareas se guardan automáticamente en un archivo JSON (`tasks.json`).
- **Integración con IA**: Requiere una clave API de OpenAI para desglosar tareas complejas.

## Requisitos

- Python 3.8 o superior
- Una clave API de OpenAI (configurada en un archivo `.env`)

## Instalación

1. Clona o descarga el proyecto en tu máquina local.

2. Crea un entorno virtual (opcional pero recomendado):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # En Windows: .venv\Scripts\activate
   ```

3. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

4. Configura tu clave API de OpenAI:
   - Crea un archivo `.env` en la raíz del proyecto.
   - Agrega tu clave API:
     ```
     OPENAI_API_KEY=tu_clave_api_aqui
     ```

## Uso

Ejecuta la aplicación desde la línea de comandos:

```bash
python main.py
```

### Menú de opciones

- **1. Añadir Tarea**: Ingresa una descripción simple para una nueva tarea.
- **2. Añadir Tarea Compleja**: Ingresa una descripción compleja; la IA la dividirá en subtareas.
- **3. Listar Tareas**: Muestra todas las tareas con su ID y estado.
- **4. Completar Tarea**: Ingresa el ID de la tarea a marcar como completada.
- **5. Eliminar Tarea**: Ingresa el ID de la tarea a eliminar.
- **6. Salir**: Cierra la aplicación.

### Ejemplo de uso

```
-- Gestor de Tareas --
1. Añadir Tarea
2. Añadir Tarea Compleja
3. Listar Tareas
4. Completar Tarea
5. Eliminar Tarea
6. Salir
Elige una opcion 2
Descripción de Tarea Compleja: Organizar una fiesta de cumpleaños
```

La IA generará subtareas como:
- Comprar decoraciones
- Invitar a los invitados
- Preparar la comida
- etc.

## Estructura del Proyecto

- `main.py`: Punto de entrada de la aplicación. Contiene el menú CLI y la lógica principal.
- `task_manager.py`: Define las clases `Task` y `TaskManager`. Maneja la lógica de gestión de tareas y persistencia en JSON.
- `ai_service.py`: Servicio de integración con OpenAI para desglosar tareas complejas.
- `tasks.json`: Archivo de almacenamiento de tareas (generado automáticamente).
- `test_task_manager.py`: Pruebas unitarias para la clase `TaskManager`.
- `requirements.txt`: Lista de dependencias Python.
- `README.md`: Este archivo.

## Pruebas

El proyecto incluye pruebas unitarias para validar la funcionalidad del `TaskManager`.

Para ejecutar las pruebas:

```bash
python -m unittest test_task_manager.py
```

## Contribución

Este es un proyecto educativo. Si deseas contribuir:

1. Haz un fork del repositorio.
2. Crea una rama para tu feature (`git checkout -b feature/nueva-funcionalidad`).
3. Realiza tus cambios y agrega pruebas si es necesario.
4. Envía un pull request.

## Licencia

Este proyecto es de uso educativo y no tiene una licencia específica. Úsalo bajo tu propio riesgo.

## Notas

- Asegúrate de tener una conexión a internet para usar la funcionalidad de IA.
- El modelo de IA usado es "gpt-5" (ajusta si es necesario en `ai_service.py`).
- Las tareas se persisten en `tasks.json`, que se crea automáticamente en la raíz del proyecto.
