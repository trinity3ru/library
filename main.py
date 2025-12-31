from fastapi import FastAPI
import uvicorn
from contextlib import asynccontextmanager

 
from routers.books import router as book_router
from database import engine, Model 

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Model.metadata.create_all)
    print("BD is ready") 
    yield
    print ("BD is closed")

app = FastAPI(lifespan=lifespan,
              title="Library",
               description="Test API for books",
               version="1.0.0")
 
app.include_router(book_router)  
      
 

if __name__ == "__main__":
    uvicorn.run("main:app",host="127.0.0.1", port=8000, reload= True)