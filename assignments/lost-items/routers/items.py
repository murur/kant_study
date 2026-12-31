from fastapi import APIRouter,HTTPException
from models.item import Item,ItemOut,ItemStatus, ItemIn

router = APIRouter(prefix="/items")

items = [
    Item(
        id=1,
        name="검은색 우산",
        place="로비",
        feature="손잡이에 노란 스티커가 있어요",
        status=ItemStatus.keeping,
    ),
    Item(
        id=2,
        name="무선 이어폰",
        place="회의실",
        feature="케이스 안쪽에 이름이 적혀 있어요",
        status=ItemStatus.keeping,
    ),
    Item(
        id=3,
        name="회색 목도리",
        place="주차장",
        feature="끝부분을 파란 실로 꿰맸어요",
        status=ItemStatus.returned,
    ),
    Item(
        id=4,
        name="사원증",
        place="로비",
        feature="뒷면에 버스 카드가 들어 있어요",
        status=ItemStatus.returned,
    ),
    Item(
        id=5,
        name="텀블러",
        place="휴게실",
        feature="바닥에 숫자 27이 적혀 있어요",
        status=ItemStatus.keeping,
    ),
]

@router.get("")
def get_items()->list[ItemOut]:
  return items

@router.get("/{item_id}")
def get_item(item_id: int) -> ItemOut:
    for item in items:
        if item.id == item_id:
            return item

    raise HTTPException(
        status_code=404,
        detail=f"{item_id}번 물건이 없어요",
    )

@router.post("", status_code=201)
def create_item(new_item : ItemIn) -> ItemOut:
    new_id = 1
    for item in items:
        if item.id >= new_id:
            new_id = item.id + 1

    item = Item(
        id=new_id,
        name=new_item.name,
        place=new_item.place,
        feature=new_item.feature,
        status=ItemStatus.keeping,
    )

    items.append(item)

    return item