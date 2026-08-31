from pydantic import BaseModel, ConfigDict


class RoleResponse(BaseModel):
    id: int
    role_name: str
    is_active: bool

    model_config = ConfigDict(from_attributes=True)
