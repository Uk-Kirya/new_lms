from fastapi import Request
from starlette.templating import Jinja2Templates
from typing import Any, Dict


def global_variables(request: Request) -> Dict[str, Any]:
    """
    Global variables Dict
    :param request: Request
    :return: Dict object
    """
    return {}


templates = Jinja2Templates(directory="app/templates")
