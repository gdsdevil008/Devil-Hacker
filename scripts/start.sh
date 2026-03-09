#!/bin/bash
echo "🚀 Starting MCP Server..."

# Start Ollama if not running
if ! pgrep -x "ollama" > /dev/null; then
    ollama serve &
    sleep 5
fi

# Show public URL
echo "🌐 Your server will be available at:"
echo "   https://${CODESPACE_NAME}-3000.app.github.dev"
echo "   https://${CODESPACE_NAME}-3000.app.github.dev/sse"
echo ""

# Start MCP server
python3 server/mcp_server.py
