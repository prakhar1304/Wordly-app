import time
import psutil
from datetime import datetime
from typing import Dict, Any

from config import settings
from models.health import HealthResponse


class HealthService:
    
    def __init__(self):
        self.start_time = time.time()
    
    def get_uptime(self) -> float:
        return time.time() - self.start_time
    
    def get_system_info(self) -> Dict[str, Any]:
        try:
            return {
                "cpu_percent": psutil.cpu_percent(interval=1),
                "memory_percent": psutil.virtual_memory().percent,
                "disk_percent": psutil.disk_usage('/').percent,
            }
        except Exception:
            return {
                "cpu_percent": "N/A",
                "memory_percent": "N/A", 
                "disk_percent": "N/A",
            }
    
    def check_health(self) -> HealthResponse:
        uptime = self.get_uptime()
        system_info = self.get_system_info()
        
        status = "healthy"
        message = "Service is running normally"
        
        if isinstance(system_info.get("memory_percent"), (int, float)):
            if system_info["memory_percent"] > 90:
                status = "degraded"
                message = "High memory usage detected"
        
        if isinstance(system_info.get("cpu_percent"), (int, float)):
            if system_info["cpu_percent"] > 95:
                status = "degraded"
                message = "High CPU usage detected"
        
        return HealthResponse(
            status=status,
            message=message,
            timestamp=datetime.utcnow(),
            version=settings.APP_VERSION,
            uptime=uptime,
            details=system_info
        )
