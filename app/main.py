from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from starlette.middleware.trustedhost import TrustedHostMiddleware
from starlette.middleware.sessions import SessionMiddleware
from starlette.staticfiles import StaticFiles
from app.settings import settings
from app.settings.limiter import limiter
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

app = FastAPI(
    version="1.0.0",
    title="Los-IT LMS",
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