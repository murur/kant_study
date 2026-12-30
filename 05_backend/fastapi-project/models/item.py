"""
Pydantic
- 데이터 구조화 (클래스)
- 데이터 타입 유효성 검증
- JSON 자동 변환
"""
# Pydantic의 데이터 검증 기능을 제공하는 기본 클래스
from pydantic import BaseModel

class Item(BaseModel):
  id: int
  name: str