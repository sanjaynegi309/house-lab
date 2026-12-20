import os
import httpx
from fastapi import HTTPException, Request
from clerk_backend_api import Clerk
from clerk_backend_api.security.types import AuthenticateRequestOptions
def require_user(request: Request):
    if not request.cookies.get("__session") and not request.headers.get("authorization"):
        raise HTTPException(401, "Sign in required")
    key = os.getenv("CLERK_SECRET_KEY")
    if not key:
        raise HTTPException(503, "Authentication unavailable")
    origin = os.getenv("APP_ORIGIN", "http://localhost:8000")
    incoming = httpx.Request(request.method, str(request.url), headers=request.headers.raw)
    options = AuthenticateRequestOptions(authorized_parties=[origin])
    state = Clerk(bearer_auth=key).authenticate_request(incoming, options)
    if not state.is_signed_in:
        raise HTTPException(401, "Invalid session")
    return state.payload["sub"]