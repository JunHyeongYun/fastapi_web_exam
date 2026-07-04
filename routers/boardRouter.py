from fastapi import APIRouter, Depends, status, Request
from sqlalchemy.ext.asyncio import AsyncSession, AsyncConnection
from starlette.responses import HTMLResponse
from starlette.status import HTTP_200_OK
from starlette.templating import Jinja2Templates

from config.database import get_db
from dto.boardDTO import BoardCreate, BoardUpdate
from service.boardService import BoardService

router = APIRouter(tags=["board"]);
template = Jinja2Templates(directory="templates");
# db: AsyncConnection = Depends(get_db)
# 예시로 클라이언트가 글을 등록할 시 config쪽에 만들어둔 커넥션 객체를 생성해라는 뜻
# 글을 조회하거나 수정 삭제 등록 등 전부 커넥션 객체를 열어야 된다 !!
# 외부에서 값을 받는 즉시 커넥션 객체를 생성함
@router.post("/register", status_code=status.HTTP_201_CREATED)
async def create_board(payload: BoardCreate, db: AsyncConnection = Depends(get_db)):
    boardService = BoardService(db);
    await boardService.createBoard(payload);
    return {"success": True, "message": "게시글이 정상적으로 등록되었습니다"};

# 게시글 등록 창 띄우기
@router.get("/writer", response_class=HTMLResponse)
async def board_writer_view(request: Request):
    return template.TemplateResponse(request=request, name="board/writer.html");

@router.get("/list", response_class=HTMLResponse)
async def boardList(request: Request, db: AsyncSession = Depends(get_db)):
    boardService = BoardService(db);
    result = await boardService.getBoardList();
    #return {"data": result};
    return template.TemplateResponse(request=request, name="board/list.html", context={"board_list" : result});

@router.get("/{idx}", status_code=HTTP_200_OK)
async def boardDetail(idx: int, db: AsyncSession = Depends(get_db)):
    boardService = BoardService(db);
    result = await boardService.getBoardDetail(idx);
    return {"data": result};

@router.delete("/{idx}", status_code=status.HTTP_200_OK)
async def deleteBoard(idx: int, db: AsyncSession = Depends(get_db)):
    boardService = BoardService(db);
    await boardService.deleteBoard(idx);
    return {"success": True, "message": "게시글이 삭제되었습니다."};

@router.put("/{idx}", status_code=status.HTTP_200_OK)
async def boardUpdate(idx: int, payload: BoardUpdate, db: AsyncSession = Depends(get_db)):
    boardService = BoardService(db);
    await boardService.updateBoard(idx,payload);
    return {"success": True, "message": "게시글이 수정되었습니다."};