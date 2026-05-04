# AI Code Assistant

A responsive web application that lets you **generate code** from a problem description and **explain existing code** using a locally-running AI model (Ollama). No API keys, no cloud costs.

---

## Features

| Feature | Details |
|---|---|
| Generate Code | Describe a problem → get commented, readable code |
| Explain Code | Paste a snippet → get a beginner-friendly explanation |
| Languages | HTML, CSS, JavaScript, Python, Java, SQL |
| Dark Mode | Toggle + persisted in `localStorage` |
| Copy | One-click copy of the output |
| Download | Save output as a file with the correct extension |
| Syntax Highlighting | Powered by highlight.js |
| Loading Spinner | Visual feedback while the AI is thinking |

---

## Requirements

| Requirement | Version |
|---|---|
| Windows 11 | Any recent build |
| Python | 3.14.4 |
| Ollama | Latest (https://ollama.com) |

---

## Installation

### 1. Install Ollama

Download and install Ollama from [https://ollama.com/download](https://ollama.com/download).

After installation, pull a model. `llama3` is a good default:

```cmd
ollama pull llama3
```

You can also use `codellama`, `mistral`, `phi3`, or any other model you prefer.
If you use a different model, update `DEFAULT_MODEL` in `backend/ai_engine.py`.

### 2. Install Python dependencies

Open a Command Prompt and navigate to the `backend` folder:

```cmd
cd ai-code-assistant\backend
python -m pip install -r requirements.txt
```

---

## Running the Application

### Step 1 – Start Ollama

Ollama usually starts automatically after installation. If it is not running, start it manually:

```cmd
ollama serve
```

Leave this terminal open.

### Step 2 – Start the Flask backend

Open a **new** Command Prompt:

```cmd
cd ai-code-assistant\backend
python app.py
```

You should see:

```
 * Running on http://127.0.0.1:5000
```

Leave this terminal open.

### Step 3 – Open the frontend

Open `ai-code-assistant\frontend\index.html` directly in your browser:

```cmd
start ai-code-assistant\frontend\index.html
```

Or double-click `index.html` in File Explorer.

> **Note:** The frontend makes API calls to `http://127.0.0.1:5000`. Both the backend and the browser must be on the same machine.

---

## Project Structure

```
ai-code-assistant/
├── frontend/
│   ├── index.html      # Main HTML page
│   ├── style.css       # Styles (gradient, card, dark mode, responsive)
│   └── script.js       # Vanilla JS (tabs, API calls, output rendering)
├── backend/
│   ├── app.py          # Flask server (POST /generate, POST /explain)
│   ├── ai_engine.py    # Ollama integration and prompt building
│   └── requirements.txt
└── README.md
```

---

## API Reference

### `POST /generate`

**Request body:**
```json
{ "problem": "Write a function that reverses a string", "language": "python" }
```

**Success response (200):**
```json
{ "output": "def reverse_string(s):\n    ..." }
```

**Error response (400):**
```json
{ "error": "The 'problem' field is required and must not be empty." }
```

---

### `POST /explain`

**Request body:**
```json
{ "code": "def reverse_string(s):\n    return s[::-1]", "language": "python" }
```

**Success response (200):**
```json
{ "output": "This function takes a string and returns it reversed..." }
```

**Error response (400):**
```json
{ "error": "The 'code' field is required and must not be empty." }
```

---

## Changing the AI Model

Edit `backend/ai_engine.py` and update the `DEFAULT_MODEL` constant:

```python
DEFAULT_MODEL = "codellama"   # or "mistral", "phi3", "llama3", etc.
```

Make sure you have pulled the model first with `ollama pull <model-name>`.

---

## Troubleshooting

| Problem | Solution |
|---|---|
| `Cannot reach Ollama` | Run `ollama serve` in a terminal |
| `HTTP 503` from backend | Ollama is not running or the model is not pulled |
| Blank page / CORS error | Make sure the backend is running on port 5000 |
| Slow responses | Large models take time; try a smaller model like `phi3` |
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` again |

---

## Keyboard Shortcuts

| Shortcut | Action |
|---|---|
| `Ctrl + Enter` | Submit the active form (Generate or Explain) |
