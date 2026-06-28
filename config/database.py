from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import create_async_engine, AsyncConnection
'''
create_async_engine
- 데이터베이스와 통신할수 있는 엔진이며 내부적으로 db와 통신할 수 있는 통로

AsyncConnection
- 비동기 데이터베이스 연결 객체 
'''

# db 접속 설정
DATABASE_URL = "mysql+aiomysql://root:123456@localhost:3306/board";

# Engine 설정(실질적으로 fast api <-> db 통로 개설)
engine = create_async_engine(DATABASE_URL);

# db 커넥션 의존성 주입 함수 
async def get_db() -> AsyncGenerator[AsyncConnection, None]:
    async with engine.begin() as conn:
        yield conn