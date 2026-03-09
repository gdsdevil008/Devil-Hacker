import os

MCP_PORT = 3000
OLLAMA_URL = "http://localhost:11434"
CODESPACE_NAME = os.getenv("CODESPACE_NAME", "localhost")
PUBLIC_URL = f"https://{CODESPACE_NAME}-{MCP_PORT}.app.github.dev"
DEFAULT_MODEL = "llama2"
