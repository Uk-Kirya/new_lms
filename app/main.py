from typing import Any, AsyncGenerator

from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from starlette.middleware.trustedhost import TrustedHostMiddleware
from starlette.middleware.sessions import SessionMiddleware
from starlette.staticfiles import StaticFiles

import aiohttp
from app import models
from app.settings import settings
from app.settings.database import engine
from app.settings.limiter import limiter
from contextlib import asynccontextmanager
from app.middlewares import (
    AuthMiddleware,
    CookieMiddleware,
    FlashMiddleware,
    LoggerMiddleware,
    OptionsMiddleware,
)
from slowapi.middleware import SlowAPIMiddleware
from app.routes import (
    admin,
    auth,
    client
)
from app.settings.redis import redis_client


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncGenerator[None, Any]:
    # Создаем все базы
    async with engine.begin() as conn:
        await conn.run_sync(models.Base.metadata.create_all)

    # Создаем асинхронную HTTP сессию
    _.state.http_session = aiohttp.ClientSession(
        timeout=aiohttp.ClientTimeout(total=settings.TIMEOUT)
    )

    # Пример использования в роутах
    # session = request.app.state.http_session
    # async with session.get("https://los-it.ru") as resp:
    #     data = await resp.json()

    try:
        yield
    finally:
        await app.state.http_session.close()
        await engine.dispose()
        await redis_client.close()

app = FastAPI(
    lifespan=lifespan,
    version="1.0.0",
    title="Los-IT LMS",
    docs_url="/docs" if settings.MODE != "production" else None,
    redoc_url="/redoc" if settings.MODE != "production" else None,
)

app.state.limiter = limiter

@app.get("/", include_in_schema=False)
async def root_redirect():
    return RedirectResponse(url='/auth/login', status_code=303)

@app.get("/auth", include_in_schema=False)
async def auth_redirect():
    return RedirectResponse(url='/auth/login', status_code=303)


app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=[
        "lms.lc",
        "www.lms.lc",
    ],
)

app.add_middleware(SlowAPIMiddleware)
app.add_middleware(AuthMiddleware)
app.add_middleware(FlashMiddleware)
app.add_middleware(LoggerMiddleware)
app.add_middleware(CookieMiddleware)
app.add_middleware(OptionsMiddleware)
app.add_middleware(SessionMiddleware, secret_key=settings.SECRET_KEY)

app.include_router(auth)
app.include_router(admin)
app.include_router(client)

app.mount("/static", StaticFiles(directory="app/static"), name="static")
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")