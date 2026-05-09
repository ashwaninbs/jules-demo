import streamlit as st
from agency.spaces.local_space import LocalSpace
from todo_agent import TodoAgent
from google_agent import GoogleAgent

st.set_page_config(page_title="Agentic Todo App", layout="wide")

# Initialize agents in session state
if 'space' not in st.session_state:
    st.session_state.space = LocalSpace()
    st.session_state.todo_agent = st.session_state.space.add_foreground(TodoAgent, "TodoAgent")
    st.session_state.google_agent = st.session_state.space.add_foreground(GoogleAgent, "GoogleAgent")

st.title("🤖 Agentic Todo App")
st.markdown("Interact with your Todo Agent and Google AI Assistant.")

col1, col2 = st.columns([1, 1])

with col1:
    st.header("📝 Todo Management")

    # Add Todo
    with st.form("add_todo_form", clear_on_submit=True):
        new_task = st.text_input("New Task")
        submit_button = st.form_submit_button("Add Task")
        if submit_button and new_task:
            response = st.session_state.todo_agent.request({
                "to": "TodoAgent",
                "from": "TodoAgent",
                "action": {
                    "name": "add_todo",
                    "args": {"task": new_task}
                }
            })
            st.success(response)

    # List Todos
    st.subheader("Your Tasks")
    todos_text = st.session_state.todo_agent.request({
        "to": "TodoAgent",
        "from": "TodoAgent",
        "action": {
            "name": "list_todos",
            "args": {}
        }
    })

    if "No todos" in todos_text:
        st.info(todos_text)
    else:
        # Display each todo with a complete/remove button
        for todo in st.session_state.todo_agent.todos:
            t_col1, t_col2, t_col3 = st.columns([0.6, 0.2, 0.2])
            status = "✅" if todo["completed"] else "⏳"
            t_col1.write(f"{todo['id']}. {status} {todo['task']}")

            if not todo["completed"]:
                if t_col2.button("Complete", key=f"comp_{todo['id']}"):
                    st.session_state.todo_agent.request({
                        "to": "TodoAgent",
                        "from": "TodoAgent",
                        "action": {
                            "name": "mark_completed",
                            "args": {"todo_id": todo["id"]}
                        }
                    })
                    st.rerun()

            if t_col3.button("Remove", key=f"rem_{todo['id']}"):
                st.session_state.todo_agent.request({
                    "to": "TodoAgent",
                    "from": "TodoAgent",
                    "action": {
                        "name": "remove_todo",
                        "args": {"todo_id": todo["id"]}
                    }
                })
                st.rerun()

with col2:
    st.header("💡 Google AI Suggestions")
    theme = st.selectbox("Choose a theme", ["Work", "Home", "Fitness", "Learning", "Custom"])
    custom_theme = ""
    if theme == "Custom":
        custom_theme = st.text_input("Enter your custom theme")

    if st.button("Get Suggestions"):
        final_theme = custom_theme if theme == "Custom" else theme
        with st.spinner("Brainstorming..."):
            response = st.session_state.google_agent.request({
                "to": "GoogleAgent",
                "from": "GoogleAgent",
                "action": {
                    "name": "suggest_tasks",
                    "args": {"theme": final_theme}
                }
            })
            st.markdown(response)

st.sidebar.markdown("---")
st.sidebar.info("This app uses the Agency framework and Google ADK.")
if st.sidebar.button("Reset App"):
    st.session_state.space.destroy()
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.rerun()
