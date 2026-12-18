from fastapi import APIRouter, Request
from starlette.responses import HTMLResponse
from app.settings.template import templates

client = APIRouter(
    prefix="/my",
    tags=["client"],
)

@client.get(
    path="/",
    summary="Client page",
    response_class=HTMLResponse
)
async def client_home(
        request: Request
) -> HTMLResponse:
    """
    Client home page
    :param request: Request
    :return: Response with client home page
    """

    return templates.TemplateResponse(
        request=request,
        name="client/dashboard/index.html",
        context={}
    )
