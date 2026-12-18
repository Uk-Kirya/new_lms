from fastapi import APIRouter
from starlette.requests import Request
from starlette.responses import HTMLResponse
from app.settings.template import templates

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
        request: Request
) -> HTMLResponse:
    """
    Authenticate user
    :param request: Request
    :return: HTMLResponse
    """
    return templates.TemplateResponse(
        request=request,
        name="auth/login.html",
        context={},
    )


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