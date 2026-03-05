from pydantic import BaseModel, ValidationError
from typing import Optional, Dict, Any


class ToolCall(BaseModel):
    tools: Optional[list[str]] = None
    parameters: Optional[Dict[str, Any]] = None