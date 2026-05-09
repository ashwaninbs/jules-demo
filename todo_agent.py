from agency.agent import Agent, action

class TodoAgent(Agent):
    def __init__(self, id: str):
        super().__init__(id)
        self.todos = []
        self.next_id = 1

    @action
    def add_todo(self, task: str):
        """
        Adds a new todo task to the list.

        Args:
            task (str): The description of the task to add.
        """
        todo = {"id": self.next_id, "task": task, "completed": False}
        self.todos.append(todo)
        self.next_id += 1
        return f"Added todo: {task}"

    @action
    def list_todos(self):
        """
        Lists all the todo tasks.
        """
        if not self.todos:
            return "No todos in the list."

        output = "Your Todos:\n"
        for todo in self.todos:
            status = "[x]" if todo["completed"] else "[ ]"
            output += f"{todo['id']}. {status} {todo['task']}\n"
        return output

    @action
    def mark_completed(self, todo_id: int):
        """
        Marks a todo task as completed.

        Args:
            todo_id (int): The ID of the todo task to mark as completed.
        """
        for todo in self.todos:
            if todo["id"] == todo_id:
                todo["completed"] = True
                return f"Marked todo {todo_id} as completed."
        return f"Todo with ID {todo_id} not found."

    @action
    def remove_todo(self, todo_id: int):
        """
        Removes a todo task from the list.

        Args:
            todo_id (int): The ID of the todo task to remove.
        """
        for i, todo in enumerate(self.todos):
            if todo["id"] == todo_id:
                removed = self.todos.pop(i)
                return f"Removed todo: {removed['task']}"
        return f"Todo with ID {todo_id} not found."
