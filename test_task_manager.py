import unittest
import io
import sys
from task_manager import TaskManager

class TestTaskManager(unittest.TestCase):
    def setUp(self):
        self.tm = TaskManager()
        # Clear tasks to start fresh
        self.tm._tasks = []
        self.tm._next_id = 1

    def test_delete_existing_task(self):
        # Add a task
        self.tm.add_task("Test task")
        initial_count = len(self.tm._tasks)
        task_id = 1
        
        # Capture print output
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        # Delete the task
        self.tm.delete_task(task_id)
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Assertions
        self.assertEqual(len(self.tm._tasks), initial_count - 1)
        self.assertNotIn(task_id, [task.id for task in self.tm._tasks])
        self.assertIn(f"La tarea eliminada #{task_id}!", captured_output.getvalue())

    def test_delete_non_existing_task(self):
        initial_count = len(self.tm._tasks)
        invalid_id = 999
        
        # Capture print output
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        # Attempt to delete non-existing task
        self.tm.delete_task(invalid_id)
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Assertions
        self.assertEqual(len(self.tm._tasks), initial_count)
        self.assertIn(f"ERROR: Tarea no encontrada #{invalid_id}", captured_output.getvalue())

if __name__ == '__main__':
    unittest.main()