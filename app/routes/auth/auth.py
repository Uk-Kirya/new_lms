import uuid
from sys import path

from fastapi import APIRouter, Depends
from starlette.requests import Request
from starlette.responses import HTMLResponse, RedirectResponse
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.user.model import UserDomain
from app.logs.logger_config import log_error
from app.models import User
from app.settings import settings
from app.settings.database import get_async_db
from app.settings.redis import redis_client
from app.settings.template import templates
from app.utils.flash import set_flash
from app.utils.generate_tokens import csrf_token_gen, csrf_token_check
from app.utils.get_current_user import authorized_user
from app.utils.user_exists import user_exists

auth = APIRouter(
    prefix="/auth",
    tags=["auth"],
)

@auth.get(
    path="/login",
    summary="Authenticate user",
    response_class=HTMLResponse,
    name='login',
)
async def login(
        request: Request,
        csrf_token: str = Depends(csrf_token_gen),
        current_user: None = Depends(authorized_user),
) -> HTMLResponse:
    """
    Authenticate user
    :param request: Request
    :param csrf_token: CSRF Token
    :param current_user: Check user
    :return: HTMLResponse
    """

    return templates.TemplateResponse(
        request=request,
        name="auth/login.html",
        context={"csrf_token": csrf_token},
    )


@auth.post(
    path="login",
    response_class=RedirectResponse,
    summary="Логирование в приложении"
)
async def login_action(
        request: Request,
        db: AsyncSession = Depends(get_async_db),
        _: None = Depends(csrf_token_check),
        user: User = Depends(user_exists),
) -> RedirectResponse:
    """
    Логирование в приложени
    """

    session_id = str(uuid.uuid4())
    try:
        await redis_client.set(f"session_id:{session_id}", user.id, ex=settings.SESSION_TTL)
        await redis_client.set(f"session_id_absolute:{session_id}", user.id, ex=settings.SESSION_TTL_ABSOLUTE)
    except Exception as e:
        log_error(request, e)
        await set_flash(request=request, messages=['Возникла ошибка при создании сессии Redis'], category='warning')
        return RedirectResponse(url="/", status_code=303)

    UserDomain(user).set_last_login()
    await db.commit()

    default_url = "/my" if user.role.name == 'user' else "/admin"
    next_url = request.session.pop("next_url", default_url)
    response = RedirectResponse(url=next_url, status_code=303)
    response.set_cookie(
        "session_id",
        session_id,
        httponly=False if settings.MODE != "production" else True,
        secure=False if settings.MODE != "production" else True,
        samesite="lax",
        max_age=settings.SESSION_TTL,
    )

    return response


@auth.get(
    path="/register",
    summary="Registration user",
    response_class=HTMLResponse,
    name='register',
)
async def register(
        request: Request
) -> HTMLResponse:
    """
    Registration user
    :param request: Request
    :return: HTMLResponse
    """
    return templates.TemplateResponse(
        request=request,
        name="auth/register.html",
        context={},
    )


@auth.get(
    path="/reset-password",
    summary="Reset password",
    response_class=HTMLResponse,
    name='reset_password',
)
async def register(
        request: Request
) -> HTMLResponse:
    """
    Reset password
    :param request: Request
    :return: HTMLResponse
    """
    return templates.TemplateResponse(
        request=request,
        name="auth/reset-password.html",
        context={},
    )