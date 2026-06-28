from pydantic import BaseModel

'''
BaseModel
- 내가 만든 데이터의 속성을 정의할 때 상속받는 부모클래스
'''
class Item(BaseModel):
    name: str
    price: int