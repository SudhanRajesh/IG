from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request
from fastapi.responses import JSONResponse
from app.core.security import decode_jwt


class AuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # Allow login and docs routes to skip auth
        if request.url.path.startswith("/api/v1/auth/login") or request.url.path.startswith("/docs"):
            return await call_next(request)

        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            return JSONResponse({"detail": "Missing or invalid token"}, status_code=401)

        token = auth_header.split(" ")[1]

        try:
            payload = decode_jwt(token)
            request.state.user = payload
        except Exception:
            return JSONResponse({"detail": "Invalid token"}, status_code=401)

        return await call_next(request)

