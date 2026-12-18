from fastapi import APIRouter, Request
from starlette.responses import HTMLResponse
from app.settings.template import templates

admin = APIRouter(
    prefix="/admin",
    tags=["admin"],
)

@admin.get(
    path="/",
    summary="Admin page",
    response_class=HTMLResponse,
)
async def admin_index(
        request: Request,
) -> HTMLResponse:
    """
    Admin page
    :param request: Request
    :return: Response with HTML template
    """

    return templates.TemplateResponse(
        request=request,
        name="admin/dashboard/index.html",
        context={},
    )