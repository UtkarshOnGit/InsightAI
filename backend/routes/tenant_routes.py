from fastapi import APIRouter
from schemas.tenant_schema import TenantCreate
from services.tenant_service import create_tenant

router = APIRouter()


@router.post("/register-company")
async def register_company(data: TenantCreate):

    tenant = await create_tenant(data)

    return {
        "message": "Company registered successfully",
        "tenant_id": tenant["_id"]
    }