from datetime import date
from pydantic import BaseModel

# Schemas define what data goes into your API and what data comes out. In FastAPI, these are built using Pydantic models.
# They act as a strict bouncer—if a user sends an integer instead of an email, the schema rejects it before your logic ever runs.
# What the user must send to create an account

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

# What the API sends back (notice we hide the password!)
class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr