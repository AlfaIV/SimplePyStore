from pydantic import BaseModel


class Good(BaseModel):
    id: int
    name: str
    description: str
    mark: int
