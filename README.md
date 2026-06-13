# Live AI Agent

A simple local Python AI agent with a desktop chat interface.

## What this does

- Opens a desktop window for asking questions
- Sends your questions to OpenAI's Chat API
- Displays the AI answer in a chat-style conversation

## Setup

1. Install Python 3.10 or newer.
2. Create a virtual environment:

```powershell
cd "c:\Users\Harshit Ruhal\New folder"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```powershell
pip install -r requirements.txt
```

4. Copy `.env.example` to `.env` and add your API key:

```powershell
copy .env.example .env
```

Then open `.env` and set:

```text
OPENAI_API_KEY=your_api_key_here
```

5. Run the desktop app:

```powershell
python app.py
```

## Run the shared chat server

To start a local HTTP API that others can query over the network:

```powershell
python server.py
```

Then send a POST request to `http://localhost:8000/ask` with JSON like:

```json
{
  "question": "What is the capital of France?"
}
```
If you want to access the server from another device on your local network, use your PC's IP address instead of `localhost`.

Example PowerShell request using `Invoke-RestMethod`:

```powershell
Invoke-RestMethod -Method Post -Uri http://localhost:8000/ask -ContentType application/json -Body '{"question":"Hello!"}'
```
## Notes

- This project uses the OpenAI API. If you want a fully offline solution later, I can help you add a local model backend.
- Anyone with access to this app can ask questions and get replies.
