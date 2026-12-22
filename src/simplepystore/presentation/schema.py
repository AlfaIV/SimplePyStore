from pydantic import BaseModel


class CreateGoodResponseDTO(BaseModel):
    name: str
    description: str

class CreateGoodRequestDTO(BaseModel):
    id: int
    name: str
    description: str

class DeleteGoodDTO(BaseModel):
    id: int


class UpdateGoodDTO(BaseModel):
    id: int
    name: str
    description: str
