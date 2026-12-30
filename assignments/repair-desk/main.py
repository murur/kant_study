from fastapi import FastAPI
from routers import repairs

app = FastAPI(title="수리점")
app.include_router(repairs.router)

@app.get("/")
def root():
  return {"message": "수리점 API예요"}
