# fastapi 패키지에서 FastAPI 클래스를 가져온다
from fastapi import FastAPI
from routers.items import router as items_router # Alias

app = FastAPI(title="상품")

# GET, POST, PUT, PATCH, DELETE

# GET 메서드 
# 데코레이터 문법
# URL 경로 / -> 서버의 루트 경로
@app.get("/")
def root():
  return {"message":"Hello World"}

# http://127.0.0.1/ping
@app.get("/ping")
def check_server():
  return {"status": "pong"}

# 상품에 관련된 라우터를 FastAPI 등록
app.include_router(items_router)