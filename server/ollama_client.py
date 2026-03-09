import httpx
from .config import OLLAMA_URL, DEFAULT_MODEL

class OllamaClient:
    def __init__(self):
        self.client = httpx.AsyncClient(timeout=30.0)
        self.base_url = OLLAMA_URL
        
    async def generate(self, prompt: str, model: str = DEFAULT_MODEL) -> str:
        try:
            response = await self.client.post(
                f"{self.base_url}/api/generate",
                json={"model": model, "prompt": prompt, "stream": False}
            )
            return response.json().get("response", "")
        except Exception as e:
            return f"Error: {str(e)}"
    
    async def chat(self, message: str) -> str:
        return await self.generate(message)
    
    async def close(self):
        await self.client.aclose()
