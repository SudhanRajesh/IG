from fastapi import FastAPI
from fastapi.security import OAuth2PasswordBearer
from app.core.config import settings
from app.middleware.auth import AuthMiddleware
from app.middleware.logging import LoggingMiddleware
from app.middleware.error_handler import register_exception_handlers
from app.api.v1.auth import router as auth_router

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

app = FastAPI(title=settings.PROJECT_NAME, version=settings.VERSION)

# Middleware
app.add_middleware(LoggingMiddleware)
app.add_middleware(AuthMiddleware)

# Error handlers
register_exception_handlers(app)

# Include API routers
app.include_router(auth_router, prefix="/api/v1")

@app.get("/")
def root():
    return {"message": "IGI Backend Running"}
