"""
Module defining Pydantic schemas used across the application.
Includes models for tool call parameters and any shared data structures.
"""

from pydantic import BaseModel, ValidationError
from typing import Optional, Dict, Any


class ToolCall(BaseModel):
    tools: Optional[list[str]] = None
    parameters: Optional[Dict[str, Any]] = None