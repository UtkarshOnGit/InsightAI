from pydantic import BaseModel, EmailStr


class TenantCreate(BaseModel):

    company_name: str
    email: EmailStr