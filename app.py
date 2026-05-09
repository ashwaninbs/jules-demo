import sys
import shlex
from agency.spaces.local_space import LocalSpace
from todo_agent import TodoAgent
from google_agent import GoogleAgent

def print_help():
    print("\nAvailable commands:")
    print("  TodoAgent add_todo <task>")
    print("  TodoAgent list_todos")
    print("  TodoAgent mark_completed <todo_id>")
    print("  TodoAgent remove_todo <todo_id>")
    print("  GoogleAgent suggest_tasks <theme>")
    print("  help - Show this help message")
    print("  exit - Quit the application\n")

def main():
    print("Initializing Agentic Todo App...")

    # Create the Agency space
    space = LocalSpace()

    # Add agents to the space
    try:
        todo_agent = space.add_foreground(TodoAgent, "TodoAgent")
        google_agent = space.add_foreground(GoogleAgent, "GoogleAgent")
    except Exception as e:
        print(f"Failed to initialize agents: {e}")
        return

    print("\n--- Welcome to the Agentic Todo App ---")
    print("Available agents: TodoAgent, GoogleAgent")
    print_help()

    while True:
        try:
            line = input("You > ").strip()
            if line.lower() == 'exit':
                break
            if line.lower() == 'help':
                print_help()
                continue
            if not line:
                continue

            # Use shlex to properly handle quoted arguments
            try:
                parts = shlex.split(line)
            except ValueError as e:
                print(f"Command error: {e}")
                continue

            if len(parts) < 2:
                print("Usage: <AgentName> <ActionName> [Args]")
                continue

            agent_name = parts[0]
            action_name = parts[1]
            args = parts[2:]

            target_agent = None
            if agent_name == "TodoAgent":
                target_agent = todo_agent
            elif agent_name == "GoogleAgent":
                target_agent = google_agent
            else:
                print(f"Unknown agent: {agent_name}")
                continue

            # Prepare message for agency
            message = {
                "to": agent_name,
                "from": agent_name,
                "action": {
                    "name": action_name,
                    "args": {}
                }
            }

            # Action-specific argument mapping
            try:
                if action_name == "add_todo":
                    if not args: raise ValueError("task description required")
                    message["action"]["args"]["task"] = args[0]
                elif action_name in ["mark_completed", "remove_todo"]:
                    if not args: raise ValueError("todo_id required")
                    message["action"]["args"]["todo_id"] = int(args[0])
                elif action_name == "suggest_tasks":
                    if not args: raise ValueError("theme required")
                    message["action"]["args"]["theme"] = args[0]
                elif action_name == "list_todos":
                    pass
                else:
                    print(f"Unknown action '{action_name}' for agent '{agent_name}'")
                    continue
            except (ValueError, IndexError) as e:
                print(f"Argument error: {e}")
                continue

            # Use request to get a synchronous response
            try:
                response = target_agent.request(message)
                print(f"\n{agent_name} > {response}\n")
            except Exception as e:
                print(f"Error calling {agent_name}: {e}")

        except (KeyboardInterrupt, EOFError):
            break

    print("\nShutting down...")
    space.destroy()

if __name__ == "__main__":
    main()
