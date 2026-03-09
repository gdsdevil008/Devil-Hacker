#!/bin/bash
set -e

echo "🚀 Installing Ollama and dependencies..."

# Update system
sudo apt-get update
sudo apt-get install -y curl jq python3-pip

# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Install Python packages
pip3 install fastapi uvicorn httpx mcp starlette psutil

# Start Ollama in background
ollama serve &
sleep 5

# Pull llama2 model (smaller, faster for testing)
ollama pull llama2 &

echo "✅ Setup complete!"
echo "👉 Run 'python3 server/mcp_server.py' to start the server"
