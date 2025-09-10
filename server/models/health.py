
from pydantic import BaseModel
from datetime import datetime
from typing import Dict, Any


class HealthResponse(BaseModel):
    
    status: str
    message: str
    timestamp: datetime
    version: str
    uptime: float
    details: Dict[str, Any] = {}

    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }
