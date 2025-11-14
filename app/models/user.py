from sqlmodel import SQLModel, Field
from typing import Optional

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str
    first_name: str
    last_name: str
    is_active: bool = True
    role: str
    hashed_password: str
    phone: Optional[str] = None
    location: Optional[str] = None