from fastapi import APIRouter, status

from simplepystore.presentation.controller import create_goods_controller
from simplepystore.presentation.schema import DeleteGoodDTO, UpdateGoodDTO, CreateGoodResponseDTO, CreateGoodRequestDTO

name = "goods"

router = APIRouter(prefix=f"/{name}")

@router.post("/")
async def create_goods(newGood: CreateGoodResponseDTO):
    try:
        return create_goods_controller(newGood)
    except BaseException as exp:
        print(f'ERROR - create_goods - {exp}')
        return status.HTTP_500_INTERNAL_SERVER_ERROR


# @router.get("/")
# async def goods_list():
#     return []


# @router.get("/{good_id}")
# async def good(good_id: int):
#     return router


# @router.delete("/")
# async def delete_good(good: DeleteGoodDTO):
#     return good


# @router.patch("/")
# async def update_good(good: UpdateGoodDTO):
#     return good
