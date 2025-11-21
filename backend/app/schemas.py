from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    email: EmailStr

    class Config:
        orm_mode = True

class PropertyOut(BaseModel):
    id: int
    title: str
    description: str
    price: float
    location: str
    image_url: str

    class Config:
        orm_mode = True

class InvestmentCreate(BaseModel):
    property_id: int
    amount: float
