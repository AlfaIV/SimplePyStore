from simplepystore.presentation.schema import CreateGoodResponseDTO, CreateGoodRequestDTO


def create_goods_controller(request: CreateGoodResponseDTO) -> CreateGoodRequestDTO:
    result = CreateGoodRequestDTO(
        **request.model_dump(),
        id=123,
    )
    return result   
