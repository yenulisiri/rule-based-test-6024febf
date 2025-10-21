class Todo:
    def __init__(self, title: string=None, completion_status: boolean=None):
        self.title = title
        self.completion_status = completion_status
    def __init__(self, title: string):
        pass
    def toggle_status(self):
        pass
    def __str__(self):
        pass

class TodoList:
    def __init__(self, items: list[Todo]=None, todo : manages/contains=None):
        self.items = items
        self.todo : manages/contains = todo : manages/contains
    def add_item(self, todo: Todo):
        self._item.append(todo)
    def remove_item(self, index: int):
        if index in self._item:
            self._item.remove(index)
    def get_item(self, index: int):
        return None
    def toggle_item_status(self, index: int):
        pass
    def display_items(self):
        pass
    def get_num_items(self):
        return None

class TodoUI:
    def __init__(self, todo_list: TodoList=None):
        self.todo_list = todo_list
    def display_menu(self):
        pass
    def get_user_choice(self):
        return None
    def run(self):
        pass
    def create_task(self):
        pass
    def view_tasks(self):
        pass
    def toggle_task_status(self):
        pass
    def remove_task(self):
        if item in self._task:
            self._task.remove(item)
    def display_message(self, message: string):
        pass
    def get_input(self, prompt: string):
        return None

if __name__ == "__main__":
    todo_list = TodoList()
    try:
        todo_ui = TodoUI(todo_list)
    except TypeError:
        todo_ui = TodoUI()
    if hasattr(todo_ui, 'todo_list') and getattr(todo_ui, 'todo_list', None) is None:
        setattr(todo_ui, 'todo_list', todo_list)
    if hasattr(todo_ui, 'start') and callable(getattr(todo_ui, 'start')):
        todo_ui.start()

