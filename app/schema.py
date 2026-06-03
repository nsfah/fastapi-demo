from pydantic import BaseModel, ConfigDict


class ConstantUpsert(BaseModel):
    value: str


class ConstantResponse(BaseModel):
    id: int
    value: str

    model_config = ConfigDict(from_attributes=True)
