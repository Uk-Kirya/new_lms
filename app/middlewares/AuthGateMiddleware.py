from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request

class AuthGateMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):

        if request.url.path.startswith('/admin') and not await is_admin(request):
            return RedirectResponse(url="/auth/login", status_code=303)

        return response