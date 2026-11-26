import getpass
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.router import api_router
from dotenv import load_dotenv
from contextlib import asynccontextmanager
from app.core.pg_connection import engine
from app.core.redis_connection import redis_client, redis_pool
from app.core.settings.settings import settings
from app.utils.utils import Utils

load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):
    await redis_client.ping()
    yield
    await redis_client.aclose()
    await redis_pool.disconnect()
    await engine.dispose()


app = FastAPI(title="KuroVault", lifespan=lifespan, version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(api_router, prefix="/api/v1")

if __name__ == "__main__":
    import uvicorn

    Utils.log(f"Kurovault is up and running on port 3000...")
    uvicorn.run("app.main:app", reload=True)
