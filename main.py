from fastapi import FastAPI, HTTPException, Request, Response # fastapi 라는 패키지에서 FastAPI 라는 클래스를 가져옴
from starlette.templating import Jinja2Templates

from models.item import Item
from routers.boardRouter import router as board_router

app = FastAPI() # FastAPI 인스턴스 생성
app.include_router(board_router, prefix="/board") # 현재 routers쪽에 /board 라는 경로를 포함시킴
template = Jinja2Templates(directory="templates")
'''
pip install jinja2
- 웹 페이지를 동적으로 생성할 수 있게 도와주는 템플릿 엔진 
현재 templeate 압축파일을 내려받아서 압축 해제 후 프로젝트 루트경로에 붙혀넣으세요 ~~ 

/ 경로
- 웹 사이트에 가장 첫 페이지(메인페이지)를 뜻함 한마디로 루트경로 
브라우저에서 naver.com을 치고 엔터하면 실제로 뒤에 슬래시가 생략된 naver.com/ 으로 접속하는것

@app.get() -> 조회 
- 서버에 있는 데이터를 가져오라는 요청 
- url 두에 파라메타를 추가햐여 데이터를 전달 url에 전달된 값이 노출됨 

@app.post()
- 서버에 데이터를 등록하는 요청을 이용할 때 사용한다 
- 로그인, 글작성 등 중요 데이터를 서버로 보낼 때 사용한다 
데이터가 url에 노출되지 않고 숨겨져서 전송된다 

@app.put()
- 서버에 있는 데이터를 새로운 내용으로 변경할 때 사용 

@app.delete()
- 서버에 있는 데이터를 삭제하는 요청을 할 때 사용 
'''
@app.get("/")
async def home(request: Request):
    return template.TemplateResponse(request, "index.html");

'''
슬래시를 기준 삼아 뒤에 경로를 붙히면 페이지를 나누게 된다 
현재 itmes 뒤에 오는 값을 item_id 라는 이름으로 파라메타를 받는다 
'''
@app.get("/items/{item_id}")
async def read_item(item_id):
    return {"item_id": item_id}

# 데이터베이스 역할을 할 파이썬 리스트
items_db = [
    {"item_id": 1, "name": "노트북", "price": 150000},
    {"item_id": 2, "name": "마우스", "price": 50000},
    {"item_id": 3, "name": "키보드", "price": 120000},
    {"item_id": 4, "name": "모니터", "price": 350000},
    {"item_id": 5, "name": "아이패드", "price": 900000},
]

'''
퀴즈!!
1. /product 라는 경로로 접근을 하면 items_db 에 있는 요소들이 전체 출력이 되어야 함 !! 
2. 특정 상품 하나만 조회 인자로 item_id 값을 넘겨받으면 됨 /product/{item_id}
'''
@app.get("/product")
async def all_products():
    return items_db;

# 특정 상품 하나만 조회 '3'
@app.get("/product/{item_id}")
async def get_item(item_id: int):
    # 리스트를 순회하면서 사용자가 요청한 item_id  값과 일치하는 상품 찾기
    # 현재 리스트 안에 딕셔너리가 있는 형태
    for item in items_db:
        # 리스트에 저장된 해당 키값에 접근해서 일치하는 값을 찾음
        if item["item_id"] == item_id:
            return item;
    raise HTTPException(status_code=404, detail="상품을 찾을 수 없습니다.")

@app.post("/product/register")
async def create_item(item: Item):
    '''
    if items_db else 1 => 리스트가 비었는지 안비었는지 확인
    items_db[-1]["item_id"] + 1 => 리스트의 맨 끝 요소의 딕셔너리의 키값에
    접근해서 +1을 더한다 예를들어 마지막이 5라면 새 딕셔너리의 item_id 값은 6이됨
    '''
    new_id = items_db[-1]["item_id"] + 1 if items_db else 1
    new_item = {"item_id": new_id, "name": item.name, "price": item.price}
    items_db.append(new_item);
    return {"message": "상품이 등록되었습니다", "data": new_item};

# 상품 정보 삭제
@app.delete("/product/delete/{item_id}")
async def delete_item(item_id: int):
    for index, item in enumerate(items_db):
        if item["item_id"] == item_id:
            deleted_item = items_db.pop(index);
            return {"message": "상품이 삭제되었습니다", "data": deleted_item};
    return HTTPException(status_code=404, detail="삭제할 상품을 찾을 수 없습니다");

# 상품정보수정
@app.put("/product/{item_id}")
async def update_item(item_id: int, updated_item: Item):
    for item in items_db:
        if item["item_id"] == item_id:
            item["name"] = updated_item.name;
            item["price"] = updated_item.price;
            return {"message": "상품 정보가 수정되었습니다.", "data": item};
    return HTTPException(status_code=404, detail="수정할 상품을 찾을 수 없습니다.");

'''
main 함수는 시작함수이다 
fast api 애플리케이션이 시작될 때 제일 먼저 실행되는 함수 
fast api 실행 명령어 => uvicorn main:app

127.0.0.1 == localhost
- 인터넷 상에 모든 컴퓨터는 자기만의 ip 주소를 가진다 그중 해당 ip 주소는 
지금 내가 쓰고 있는 이 컴퓨터를 가리키는 특수 주소이다 
외부에서는 내 애플리케이션에 접근할 수 없고 오직 내 컴퓨터에서만 접속할 수 있다 

port
- 컴퓨터 안에는 여러가지 수많은 프로그램이 작동하고 있는데 포트는 이 프로그램들이 
데이터를 주고받을 전용 문이라고 생각하면됨 
'''
if __name__ == '__main__':
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
