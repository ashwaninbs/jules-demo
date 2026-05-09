import unittest
from todo_agent import TodoAgent
from google_agent import GoogleAgent

class TestTodoApp(unittest.TestCase):
    def test_todo_agent_direct(self):
        agent = TodoAgent("TodoAgent")

        # Add a todo
        response = agent.add_todo("Test task")
        self.assertIn("Added todo: Test task", response)
        self.assertEqual(len(agent.todos), 1)

        # List todos
        response = agent.list_todos()
        self.assertIn("1. [ ] Test task", response)

        # Mark as completed
        response = agent.mark_completed(1)
        self.assertIn("Marked todo 1 as completed", response)
        self.assertTrue(agent.todos[0]["completed"])

        # Remove it
        response = agent.remove_todo(1)
        self.assertIn("Removed todo: Test task", response)
        self.assertEqual(len(agent.todos), 0)

    def test_google_agent_suggestion(self):
        agent = GoogleAgent("GoogleAgent")
        response = agent.suggest_tasks("work")
        self.assertIn("Google AI Suggestions for 'work'", response)
        self.assertIn("Respond to urgent emails", response)

if __name__ == "__main__":
    unittest.main()
