# Agentic Todo App

This is a demonstration of an agentic todo application using the `agency` framework and integrating Google's Agent Development Kit (ADK).

## Project Structure

- `streamlit_app.py`: The web-based application entry point using Streamlit.
- `todo_agent.py`: Defines the `TodoAgent`, which handles todo list management.
- `google_agent.py`: Defines the `GoogleAgent`, which integrates with Google ADK for brainstorming and suggestions.
- `app.py`: Legacy CLI entry point.
- `test_todo_app.py`: Unit tests for the agents.
- `requirements.txt`: Project dependencies.

## Setup

1. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. (Optional) Set up your Gemini API key for Google ADK:
   ```bash
   export GOOGLE_API_KEY=your_api_key
   ```

## Running the Web App

Run the application with:
```bash
streamlit run streamlit_app.py
```

The app will open in your default browser, allowing you to:
- Add, complete, and remove tasks via the **Todo Agent**.
- Get AI-powered task suggestions via the **Google Agent**.

## Running the CLI App (Legacy)

Run the CLI version with:
```bash
python3 app.py
```

## Running Tests

Run the tests with:
```bash
python3 test_todo_app.py
```
