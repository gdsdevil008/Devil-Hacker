#!/usr/bin/env python3
import asyncio
import logging
from mcp.server import Server, NotificationOptions
from mcp.server.models import InitializationOptions
from mcp.server.sse import SseServerTransport
from starlette.applications import Starlette
from starlette.routing import Route
import uvicorn

from server.tools.ai_tools import AITools
from server.tools.system_tools import SystemTools
from server.config import MCP_PORT, PUBLIC_URL

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class MCPServer:
    def __init__(self):
        self.server = Server("ollama-android")
        self.ai_tools = AITools()
        self.system_tools = SystemTools()
        
    def register_tools(self):
        """Register all tools with the server"""
        tools = [
            ("ask_llama", "Ask Llama 2 a question", self.ai_tools.ask_llama),
            ("chat", "Chat with AI", self.ai_tools.chat),
            ("summarize", "Summarize text", self.ai_tools.summarize),
            ("translate", "Translate text", self.ai_tools.translate),
            ("generate_code", "Generate code", self.ai_tools.generate_code),
            ("system_info", "Get system information", self.system_tools.system_info),
            ("server_url", "Get server URL", self.system_tools.server_url),
            ("list_files", "List files", self.system_tools.list_files),
        ]
        
        for name, desc, handler in tools:
            self.server.add_tool(name=name, description=desc, handler=handler)
        
        logger.info(f"✅ Registered {len(tools)} tools")
    
    async def run(self):
        """Run server with SSE transport"""
        sse = SseServerTransport("/messages")
        
        async def handle_sse(request):
            async with sse.connect_sse(
                request.scope, request.receive, request._send
            ) as streams:
                await self.server.run(
                    streams[0], streams[1],
                    InitializationOptions(
                        server_name="ollama-android",
                        server_version="1.0.0",
                        capabilities=self.server.get_capabilities(
                            notification_options=NotificationOptions(),
                            experimental_capabilities={},
                        ),
                    )
                )
        
        app = Starlette(routes=[
            Route("/sse", endpoint=handle_sse),
            Route("/messages", endpoint=sse.handle_post_message, methods=["POST"]),
            Route("/health", endpoint=lambda r: {"status": "ok"}),
        ])
        
        logger.info(f"🌐 Public URL: {PUBLIC_URL}")
        logger.info(f"📡 SSE Endpoint: {PUBLIC_URL}/sse")
        
        config = uvicorn.Config(app, host="0.0.0.0", port=MCP_PORT, log_level="info")
        server = uvicorn.Server(config)
        await server.serve()

async def main():
    server = MCPServer()
    server.register_tools()
    await server.run()

if __name__ == "__main__":
    asyncio.run(main())
