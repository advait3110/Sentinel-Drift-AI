
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.scans import router as scans_router
from app.core.config import (
    APP_NAME,
    APP_VERSION,
    CORS_ORIGINS,
    ENVIRONMENT,
    LOG_LEVEL,
)
from app.services.rule_engine import get_rules
from app.services.scan_repository import StorageError, get_repository


# --------------------------------------------------
# LOGGING
# --------------------------------------------------

logging.basicConfig(
    level=LOG_LEVEL,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)

logger = logging.getLogger("sentinel_drift")


# --------------------------------------------------
# APPLICATION LIFECYCLE
# --------------------------------------------------

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Initialize application resources and validate security rules.
    """

    logger.info("Starting %s version %s", APP_NAME, APP_VERSION)

    # Validate security rules during application startup.
    rules = get_rules()
    logger.info("Loaded %d security rules.", len(rules))

    # Initialize storage.
    repo = get_repository()
    logger.info("Storage provider: %s", type(repo).__name__)

    try:
        repo.check()
        logger.info("Storage connectivity verified.")

    except StorageError:
        # Allow startup so that health checks can report degraded storage.
        logger.exception("Storage connectivity check failed.")

    yield

    logger.info("Shutting down %s.", APP_NAME)


# --------------------------------------------------
# FASTAPI APPLICATION
# --------------------------------------------------

app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description=(
        "AI-Powered Security Control Drift "
        "& Misconfiguration Detection"
    ),
    lifespan=lifespan,
    docs_url=None if ENVIRONMENT == "production" else "/docs",
    redoc_url=None if ENVIRONMENT == "production" else "/redoc",
)


# --------------------------------------------------
# GLOBAL EXCEPTION HANDLING
# --------------------------------------------------

@app.middleware("http")
async def catch_unhandled_errors(request: Request, call_next):
    """
    Log unexpected application errors and return a consistent JSON response.
    """

    try:
        return await call_next(request)

    except Exception:
        logger.exception(
            "Unhandled error on %s %s",
            request.method,
            request.url.path,
        )

        return JSONResponse(
            status_code=500,
            content={
                "error": "internal_error",
                "detail": "Unexpected server error.",
            },
        )


# --------------------------------------------------
# CORS CONFIGURATION
# --------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=[
        "GET",
        "POST",
        "PUT",
        "PATCH",
        "DELETE",
        "OPTIONS",
    ],
    allow_headers=[
        "Authorization",
        "Content-Type",
    ],
)


# --------------------------------------------------
# CUSTOM EXCEPTION HANDLERS
# --------------------------------------------------

@app.exception_handler(StorageError)
async def storage_error_handler(
    request: Request,
    exc: StorageError,
):
    logger.error(
        "Storage error on %s: %s",
        request.url.path,
        exc,
    )

    return JSONResponse(
        status_code=503,
        content={
            "error": "storage_unavailable",
            "detail": "Storage service is temporarily unavailable.",
        },
    )


@app.exception_handler(ValueError)
async def value_error_handler(
    request: Request,
    exc: ValueError,
):
    logger.warning(
        "Invalid input on %s: %s",
        request.url.path,
        exc,
    )

    return JSONResponse(
        status_code=400,
        content={
            "error": "invalid_input",
            "detail": str(exc),
        },
    )


@app.exception_handler(RequestValidationError)
async def validation_error_handler(
    request: Request,
    exc: RequestValidationError,
):
    return JSONResponse(
        status_code=422,
        content={
            "error": "validation_error",
            "detail": exc.errors(),
        },
    )


# --------------------------------------------------
# API ROUTES
# --------------------------------------------------

app.include_router(scans_router)


# --------------------------------------------------
# ROOT ENDPOINT
# --------------------------------------------------

@app.get("/", tags=["system"])
async def root():
    return {
        "status": "running",
        "project": APP_NAME,
        "version": APP_VERSION,
    }


# --------------------------------------------------
# HEALTH CHECK ENDPOINT
# --------------------------------------------------

@app.get("/health", tags=["system"])
async def health():
    """
    Check application and storage availability.
    """

    repo = get_repository()

    result = {
        "status": "ok",
        "project": APP_NAME,
        "version": APP_VERSION,
        "rules_loaded": len(get_rules()),
        "storage": type(repo).__name__,
        "storage_ok": True,
        "storage_error": None,
    }

    try:
        repo.check()

    except StorageError:
        logger.exception("Health check detected a storage failure.")

        result.update(
            status="degraded",
            storage_ok=False,
            storage_error="Storage service is unavailable.",
        )

    return result
