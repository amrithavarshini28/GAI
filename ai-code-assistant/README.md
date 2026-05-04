# Ruby

Ruby is a local web tool for generating code, explaining snippets, and learning programming concepts with an OpenRouter-backed AI model.

The frontend is a static landing page plus an embedded workspace. The backend is a Flask API that talks to OpenRouter.

---

## What Ruby Does

| Mode | Purpose |
|---|---|
| Generate Code | Turn a problem statement into structured code, logic, and explanation |
| Explain Code | Paste code and get a beginner-friendly Markdown explanation |
| Concept Tutor | Ask about programming or computer-science topics |
| Docs | Built-in landing-page documentation explaining setup and usage |

Ruby supports Python, JavaScript, Java, HTML, CSS, and SQL.

---

## UI

Ruby now ships with:

- A branded landing page
- Ruby logo and tool name
- Neo liquid-glass visual theme
- Light/dark theme toggle
- Built-in docs section
- Markdown output rendering for headings, bold text, lists, inline code, and fenced code blocks

---

## Requirements

| Requirement | Version |
|---|---|
| Python | 3.14.4 |
| OpenRouter API key | Create one at https://openrouter.ai/keys |

---

## Configure OpenRouter

Create `backend/.env` from the example:

```sh
cp backend/.env.example backend/.env
```

On Windows Command Prompt:

```cmd
copy backend\.env.example backend\.env
```

Set your API key:

```env
OPENROUTER_API_KEY=your_openrouter_api_key_here
OPENROUTER_MODEL=qwen/qwen3.6-plus
OPENROUTER_SITE_URL=http://127.0.0.1:5000
OPENROUTER_APP_NAME=Ruby
OPENROUTER_TIMEOUT_SECONDS=45
OPENROUTER_GENERATE_MAX_TOKENS=1800
OPENROUTER_EXPLAIN_MAX_TOKENS=1800
OPENROUTER_CONCEPT_MAX_TOKENS=1400
```

The default model is `qwen/qwen3.6-plus`. You can replace it with any OpenRouter model ID.
Lower the max token values if you want shorter, faster answers.

---

## Install Backend Dependencies

```sh
cd backend
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows Command Prompt:

```cmd
cd backend
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

---

## Run Ruby

Start the backend:

```sh
cd backend
source .venv/bin/activate
python app.py
```

The backend runs at:

```text
http://127.0.0.1:5000
```

Start the frontend:

```sh
cd frontend
python -m http.server 5174
```

Open:

```text
http://127.0.0.1:5174
```

---

## API Reference

### `POST /generate`

```json
{ "problem": "Write a function that reverses a string", "language": "python" }
```

### `POST /explain`

```json
{ "code": "def reverse_string(s):\n    return s[::-1]", "language": "python" }
```

### `POST /concept`

```json
{ "topic": "TCP layer", "language": "general" }
```

All successful responses return:

```json
{ "output": "..." }
```

---

## Markdown Rendering

Ruby renders AI output that looks like:

````md
📌 DEFINITION
The TCP layer guarantees ordered and reliable delivery.

1. **Handshake:** Devices agree on a connection.
2. **Chunking:** Data is split into segments.

```python
import socket
tcp_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
```
````

Supported output formatting:

- Section headings, including icon-prefixed headings
- Numbered and bullet lists
- `**bold**`, `*italic*`, and inline `code`
- Fenced code blocks with syntax highlighting

---

## Project Structure

```text
ai-code-assistant/
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── backend/
│   ├── app.py
│   ├── ai_engine.py
│   ├── concepts.py
│   ├── .env.example
│   └── requirements.txt
└── README.md
```

---

## Troubleshooting

| Problem | Solution |
|---|---|
| `OPENROUTER_API_KEY is not configured` | Add your key to `backend/.env` |
| `HTTP 503` from backend | Check your internet connection and OpenRouter key |
| `HTTP 502` from backend | Verify the OpenRouter model ID and account access |
| Blank page / CORS error | Make sure the backend is running on port 5000 |
| Missing Python package | Run `python -m pip install -r requirements.txt` inside the backend venv |

---

## Keyboard Shortcut

| Shortcut | Action |
|---|---|
| `Ctrl + Enter` | Submit the active form |
