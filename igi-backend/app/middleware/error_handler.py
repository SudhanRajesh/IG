from fastapi import FastAPI
from fastapi.responses import JSONResponse
from app.core.exceptions import ApplicationException


def register_exception_handlers(app: FastAPI):

    @app.exception_handler(ApplicationException)
    async def app_exception_handler(_, exc: ApplicationException):
        return JSONResponse(
            status_code=400,
            content={"error": exc.message}
        )

    @app.exception_handler(Exception)
    async def global_exception_handler(_, exc: Exception):
        return JSONResponse(
            status_code=500,
            content={"error": "Internal server error", "detail": str(exc)}
        )
