from pydantic import BaseModel, ConfigDict, EmailStr


class CustomerCreate(BaseModel):
    full_name: str
    email: EmailStr
    phone_number: str | None = None


class CustomerResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    phone_number: str | None = None

    model_config = ConfigDict(from_attributes=True)
