from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class BoardCreate(BaseModel):
    title: Optional[str] = None
    writer: Optional[str] = None
    content: Optional[str] = None
    fileName: Optional[str] = None
    filePath: Optional[str] = None

class BoardUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    fileName: Optional[str] = None
    filePath: Optional[str] = None