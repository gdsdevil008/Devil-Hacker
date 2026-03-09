import platform
import psutil
import os
from mcp.server import Tool

class SystemTools:
    @Tool()
    async def system_info(self) -> str:
        """Get system information"""
        info = f"""
Hostname: {platform.node()}
OS: {platform.system()} {platform.release()}
CPU: {psutil.cpu_count()} cores ({psutil.cpu_percent()}% used)
Memory: {psutil.virtual_memory().percent}% used
Disk: {psutil.disk_usage('/').percent}% used
        """
        return info.strip()
    
    @Tool()
    async def server_url(self) -> str:
        """Get the public URL of this server"""
        return f"https://{os.getenv('CODESPACE_NAME', 'unknown')}-3000.app.github.dev"
    
    @Tool()
    async def list_files(self, path: str = ".") -> str:
        """List files in directory"""
        try:
            files = os.listdir(path)
            return "\n".join(files[:20])  # First 20 files
        except Exception as e:
            return f"Error: {e}"
