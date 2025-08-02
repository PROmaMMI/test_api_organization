from fastapi import Security, HTTPException, status
from fastapi.security.api_key import APIKeyQuery, APIKeyHeader
from starlette.requests import Request
from app.core.settings import settings


API_KEY_NAME = "api_key"

api_key_query = APIKeyQuery(name=API_KEY_NAME, auto_error=False)
api_key_header = APIKeyHeader(name=API_KEY_NAME, auto_error=False)

async def get_api_key(
    api_key_query: str = Security(api_key_query),
    api_key_header: str = Security(api_key_header)
):
    if api_key_query == settings.API_KEY or api_key_header == settings.API_KEY:
        return settings.API_KEY
    else:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Could not validate API key",
        )