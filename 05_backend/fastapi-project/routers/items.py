from fastapi import APIRouter, HTTPException
from models.item import Item, ItemColor, prod_items

router = APIRouter(prefix="/items", tags=["상품"])

# =========================================
# 경로 데코레이터
# /posts/[id]
# 쿼리 매개변수 q : query
# http://127.0.0.1:8000/items/123?q=abc
# =========================================
@router.get("/items/{item_id}", summary="개별 상품 조회")
def read_item(item_id : int) -> Item:
  if item_id not in prod_items:
    raise HTTPException(status_code=404, detail="없는 아이템입니다.")
  # DB에서 해당 item_id 쿼리 리턴되는 상품명을 반환
  return prod_items[item_id]

# 퀴즈 - 1
# 상품Id, 가격, 수량을 입력받아서 합계 금액을 반환 라우터(GET 메서드)
# http://localhost:8000/items/order/1234?price=1000&qty=5
@router.get("/order/{item_id}")
def sum_price(item_id : int , price : int = 1000, qty : int = 1 ):
  return {"sum_price": price * qty}

