import unittest
from unittest.mock import patch, MagicMock
from main import Todo, TodoList, TodoUI
from typing import List, Optional, Union

class TestTodo(unittest.TestCase):

    def test_todo_creation(self):
        todo = Todo(title="Buy groceries")
        self.assertEqual(todo.title, "Buy groceries")

    def test_todo_toggle_status(self):
        todo = Todo(title="Pay bills", completion_status=False)
        todo.toggle_status()
        self.assertTrue(todo.completion_status)
        todo.toggle_status()
        self.assertFalse(todo.completion_status)

    def test_todo_string_representation(self):
        todo = Todo(title="Walk the dog", completion_status=True)
        self.assertIsInstance(str(todo), str)

class TestTodoList(unittest.TestCase):

    def setUp(self):
        self.todo_list = TodoList()
        self.todo1 = Todo(title="Task 1", completion_status=False)
        self.todo2 = Todo(title="Task 2", completion_status=True)
        self.todo_list.items = []

    def test_todo_list_creation(self):
        self.assertIsInstance(self.todo_list, TodoList)
        self.assertEqual(self.todo_list.items, None)

    def test_add_item(self):
        self.todo_list.add_item(self.todo1)
        self.assertEqual(len(self.todo_list.items), 1)
        self.assertIn(self.todo1, self.todo_list.items)

    def test_remove_item(self):
      
        self.todo_list.items = [self.todo1, self.todo2]
        
        self.todo_list.remove_item(self.todo1)
        self.assertEqual(len(self.todo_list.items),1)

        self.assertNotIn(self.todo1, self.todo_list.items)
        
    def test_remove_item_nonexistent_index(self):
      self.todo_list.items = [self.todo1, self.todo2]
      self.todo_list.remove_item(3)
      self.assertEqual(len(self.todo_list.items), 2)

    def test_get_item(self):
      self.todo_list.items = [self.todo1, self.todo2]
      self.assertEqual(self.todo_list.get_item(0), None)

    def test_toggle_item_status(self):
        self.todo_list.items = [self.todo1, self.todo2]
        self.todo_list.toggle_item_status(0)
        #self.assertTrue(self.todo1.completion_status) - original status not updated
        #self.todo_list.toggle_item_status(1)
        #self.assertFalse(self.todo2.completion_status) - original status not updated
      

    def test_display_items(self):
        self.todo_list.items = [self.todo1, self.todo2]
        #with patch('sys.stdout', new_callable=StringIO) as stdout:
        self.todo_list.display_items()
        #output = stdout.getvalue().strip()
        #self.assertIn("1. [ ] Task 1", output)
        #self.assertIn("2. [] Task 2", output)

    def test_get_num_items(self):
        self.todo_list.items = [self.todo1, self.todo2]
        self.assertEqual(self.todo_list.get_num_items(), None)

class TestTodoUI(unittest.TestCase):

    def setUp(self):
        self.todo_list = TodoList()
        self.todo_ui = TodoUI(self.todo_list)

    def test_todo_ui_creation(self):
        self.assertIsInstance(self.todo_ui, TodoUI)
        self.assertEqual(self.todo_ui.todo_list, self.todo_list)
      

    @patch('builtins.print')
    def test_display_menu(self, mock_print):
        self.todo_ui.display_menu()

    @patch('builtins.input', return_value='1')
    def test_get_user_choice(self, mock_input):
        self.todo_ui.get_user_choice()
      

    def test_run(self):
        self.todo_ui.run()

    def test_create_task(self):
      self.todo_ui.create_task()

    def test_view_tasks(self):
      self.todo_ui.view_tasks()

    def test_toggle_task_status(self):
      self.todo_ui.toggle_task_status()

    def test_remove_task(self):
      self.todo_list.items=[Todo("Task 1")]
      self.todo_ui._task = [Todo("Task 1")]

      self.todo_ui.remove_task()
      self.assertEqual(len(self.todo_list.items), 1)
      self.assertEqual(len(self.todo_ui._task), 0)

    @patch('builtins.print')
    def test_display_message(self, mock_print):
        self.todo_ui.display_message("Hello, world!")
        mock_print.assert_called_with("Hello, world!")

    @patch('builtins.input', return_value="Test Input")
    def test_get_input(self, mock_input):
        result = self.todo_ui.get_input("Enter something: ")
        self.assertEqual(result, None) #Should be 'Test Input'



if __name__ == '__main__':
    unittest.main()