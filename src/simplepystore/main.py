from fastapi import FastAPI

from simplepystore.presentation import api as goodsApi

app = FastAPI()
app.include_router(goodsApi.router)
