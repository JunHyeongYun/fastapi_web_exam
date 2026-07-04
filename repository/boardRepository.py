from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.testing import db
from dto.boardDTO import BoardCreate, BoardUpdate


class BoardRepository:
    '''
    데이터베이스에 접속해서 db와 소통하며 crud 작업을 하기 위해
    self.db 라는 변수를 통해 데이터베이스에 반영
    AsyncSession : db와 연결할 수 있는 통로
    '''
    def __init__(self, session: AsyncSession):
        self.db = session

    # 등록
    async def create_board(self, board: BoardCreate) -> int:
        query = text(
            '''
                insert into board(title, writer, content, fileName, filePath, created_at)
                values(:title, :writer, :content, :fileName, :filePath, CURRENT_DATE())
            '''
        )
        # 외부에서 전달된 값을 딕셔너리 형태로 가공
        insert_data = {
            "title": board.title,
            "writer": board.writer,
            "content": board.content,
            "fileName": board.fileName,
            "filePath": board.filePath,
        }
        # query : sql문을 가지고 있다
        # self.db.execute : 데이터베이스에 작성한 쿼리문과 가공한 데이터를 데이터 베이스에 보냄
        result = await self.db.execute(query, insert_data); # 데이터베이스에 전송
        await self.db.commit() # 데이터베이스에 최종 반영
        return result.lastrowid # 리턴된 값

    # 게시글 조회
    async def boardList(self) -> list:
        query = text(
            '''
                select idx, title, writer, content, created_at
                from board order by idx desc
            '''
        );
        # 해당 쿼리를 db로 보냄
        result = await self.db.execute(query);
        # db에서 결과가 옴
        rows = result.mappings().all();
        # 리스트에 담아서 반환
        return list(rows);

    # 게시글 상세조회
    async def detailBoard(self, idx: int) -> dict:
        query = text(
            '''
            select idx, title, writer, content, fileName, filePath, created_at
            from board where idx = :idx
            '''
        )
        result = await self.db.execute(query, {"idx": idx});
        row = result.mappings().first()
        if row:
            return dict(row);
        else:
            return None

    # 게시글 삭제
    async def deleteBoard(self, idx: int) -> int:
        query = text(
            '''
                delete from board where idx = :idx
            '''
        )
        result = await self.db.execute(query, {"idx": idx});
        await self.db.commit();
        # db 작업이 끝난후 영향을 받은 행의 개수를 반환한다
        return result.rowcount;

    # 수정
    '''
    과제)
    서비스쪽하고 라우터쪽 구현해 주시면 됩니다 
    글 등록할때 했던거 응용 하시면 됩니다 ~~   이거 다했으면 카페에 퀴즈 풀고 계시면 됩니다 ~~ 
    '''
    async def upatedBoard(self, idx: int, board: BoardUpdate):
        query = text(
            '''
                update board
                set title = :title, content = :content,
                fileName = :fileName, filePath = :filePath where idx = :idx
            '''
        )
        data = {
            "idx": idx,
            "title": board.title,
            "content": board.content,
            "fileName": board.fileName,
            "filePath": board.filePath,
        }
        result = await self.db.execute(query, data);
        await self.db.commit();
        return result.rowcount;