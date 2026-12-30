
import time
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from app.api.stock_routes import router as stock_router
from app.api.chat_routes import router as chat_router

from app.core.config import settings
from app.core.exceptions import StockNotFoundException

from app.db.base import Base
from app.db.session import engine

# Import models so SQLAlchemy registers them.
from app.models.llm_usage_model import LLMUsage
from app.models.chat_model import ChatSession, ChatMessage

# Configure application logging
logger = logging.getLogger(__name__)


# Application lifespan
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Application startup
    Base.metadata.create_all(bind=engine)
    logger.info("Database tables initialized")

    yield

    # Application shutdown
    engine.dispose()
    logger.info("Database connection pool disposed")


app = FastAPI(
    title=settings.app_name,
    debug=settings.debug,
    version=settings.version,
    lifespan=lifespan
)


# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:4200"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# Custom exception handler
@app.exception_handler(StockNotFoundException)
async def stock_not_found_handler(
    request: Request,
    exc: StockNotFoundException
):
    return JSONResponse(
        status_code=404,
        content={
            "success": False,
            "message": exc.message
        }
    )


# Request logging middleware
@app.middleware("http")
async def log_requests(request: Request, call_next):

    start_time = time.perf_counter()

    response = await call_next(request)

    execution_time = time.perf_counter() - start_time

    response.headers["X-Process-Time"] = str(execution_time)

    logger.info(
        "%s %s Status: %s Time: %.4fs",
        request.method,
        request.url.path,
        response.status_code,
        execution_time
    )

    return response


# Health check endpoint
@app.get("/")
def home():
    return {
        "message": "AI Stock Research Assistant API",
        "status": "running"
    }


# Register API routes
app.include_router(stock_router)
app.include_router(chat_router)
