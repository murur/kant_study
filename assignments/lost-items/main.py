from fastapi import FastAPI
from routers import items

app = FastAPI()

app.include_router(items.router)


@app.get("/")
def root():
    return {"message": "분실물 보관소 API예요"}