from pydantic import BaseModel
from typing import Optional, List


# Add your request and response models here

class ModerateRequest(BaseModel):
    text: str

class ModerateResponse(BaseModel):
    text: str
    classification: str
    message: str
    approved: bool