import os

import httpx
from clerk_backend_api import Clerk
from clerk_backend_api.security.types import AuthenticateRequestOptions
from fastapi import HTTPException, Request


def require_user(request: Request) -> str:
    if not request.cookies.get("__session") and not request.headers.get("authorization"):
        raise HTTPException(status_code=401, detail="Sign in required")

    key = os.getenv("CLERK_SECRET_KEY")
    if not key or "REPLACE_WITH_YOUR_OWN_KEY" in key:
        raise HTTPException(status_code=503, detail="Authentication unavailable")

    origin = os.getenv("APP_ORIGIN", "http://localhost:8000")
    incoming = httpx.Request(request.method, str(request.url), headers=request.headers.raw)
    options = AuthenticateRequestOptions(authorized_parties=[origin])
    state = Clerk(bearer_auth=key).authenticate_request(incoming, options)

    if not state.is_signed_in:
        raise HTTPException(status_code=401, detail="Invalid session")
    return state.payload["sub"]
