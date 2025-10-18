import uvicorn
from fastapi import FastAPI, Request, Form, Depends
from contextlib import asynccontextmanager
from database.database import engine, get_async_session
from database.models.models import Base
from sqlalchemy.ext.asyncio import AsyncSession
from database.models.models import UsersOrm

@asynccontextmanager
async def lifespan(app: FastAPI):
    #await wait_for_db() #Ожидание БД
    #before
    
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    #after

# FastAPI приложение
app = FastAPI(title="Telegram Mini App API", lifespan=lifespan)

# Test func
async def get_hashed_password(password:str) -> str:
    # Какая та операция хэширование пароля
    hashed_password = password
    return hashed_password

# Test database
async def add_new_user(user:UsersOrm, session:AsyncSession):
    session.add(user)
    await session.commit()

# API test endpoints
@app.get("/")
async def root():
    return {"message": "Telegram Mini App API"}

@app.post("/create_user")
async def create_user(email = Form(), 
                      full_name = Form(), 
                      password = Form(), 
                      session: AsyncSession = Depends(get_async_session)):
    
    hashed_password = await get_hashed_password(password)
    user = UsersOrm(email = email,
                    full_name = full_name,
                    hashed_password = hashed_password)
    
    async for session in get_async_session():
        async with session.begin(): 
            await add_new_user(user, session)
    return {"message": "User was successfully created"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)