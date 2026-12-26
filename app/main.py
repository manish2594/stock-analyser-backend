import time
from fastapi import FastAPI,Request
from app.api.stock_routes import router as stock_router
from app.core.config import settings

from app.core.exceptions import StockNotFoundException
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(
    title=settings.app_name,
    debug=settings.debug,
    version=settings.version
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:4200"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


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


@app.middleware("http")
async def log_reuests(request:Request,call_next):
    start_time = time.perf_counter()
    response = await call_next(request)
    execution_time = (time.perf_counter()-start_time)

    response.headers["X-Process-Time"] = str(
        execution_time
    )

    print(
        f"{request.method} {request.url.path} "
        f"Status: {response.status_code} "
        f"Time: {execution_time:.4f}s"
    )

    return response

@app.get("/")
def home():
    return {
        "message": "AI Stock Research Assistant API",
        "status": "running"
    }


app.include_router(stock_router)