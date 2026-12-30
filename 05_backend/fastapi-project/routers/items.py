from fastapi import APIRouter

router = APIRouter(prefix="/items")

# =========================================
# 경로 데코레이터
# /posts/[id]
# http://127.0.0.1:8000/items/123
# =========================================
@router.get("/items/{item_id}")
def read_item(item_id : int):
  return {"item_id":item_id}