from pydantic import BaseModel
from typing import Optional

class Token(BaseModel):
    access_token: str
    token_type: str
    user_id: int
    first_name: str
    last_name: str
    is_active: bool 
    role: str
    phone: Optional[str] = None
    location: Optional[str] = None
    
class TokenData(BaseModel):
    username: str | None = None
