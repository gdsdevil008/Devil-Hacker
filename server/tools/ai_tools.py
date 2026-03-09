from mcp.server import Tool
from ..ollama_client import OllamaClient

class AITools:
    def __init__(self):
        self.ollama = OllamaClient()
    
    @Tool()
    async def ask_llama(self, question: str) -> str:
        """Ask Llama 2 any question"""
        return await self.ollama.generate(question)
    
    @Tool()
    async def chat(self, message: str) -> str:
        """Chat with the AI assistant"""
        return await self.ollama.chat(message)
    
    @Tool()
    async def summarize(self, text: str) -> str:
        """Summarize text"""
        prompt = f"Please summarize this text concisely: {text}"
        return await self.ollama.generate(prompt)
    
    @Tool()
    async def translate(self, text: str, language: str = "Spanish") -> str:
        """Translate text to another language"""
        prompt = f"Translate this to {language}: {text}"
        return await self.ollama.generate(prompt)
    
    @Tool()
    async def generate_code(self, description: str) -> str:
        """Generate code based on description"""
        prompt = f"Write code for: {description}\nProvide only the code."
        return await self.ollama.generate(prompt)
