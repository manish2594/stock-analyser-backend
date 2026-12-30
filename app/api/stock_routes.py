from fastapi import APIRouter, HTTPException,Depends

import logging
from groq import (
    RateLimitError,
    APITimeoutError,
    APIConnectionError,
    InternalServerError,
    AuthenticationError,
    BadRequestError
)
from app.schemas.stock_schema import (
    StockAnalysisRequest,
    StockAnalysisResponse
)
from app.services.stock_service import analyze_stock,get_compny,get_all_exchange
from app.services.external_service import get_research_data
from app.services.groq_service import build_stock_research_prompt,generate_ai_response
from app.services.stock_research_service import research_stock
from app.db.session import get_db


router = APIRouter(
    prefix="/api/v1/stocks",
    tags=["Stocks"]
)

@router.get("/research-demo")
async def research_demo():
    print('test')
    return await get_research_data()


@router.post(
    "/analyze",
    response_model=StockAnalysisResponse
)
def analyze_stock_endpoint(
    request: StockAnalysisRequest
):

    result = analyze_stock(
        request.symbol,
        request.analysis_type
    )

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Stock symbol not found"
        )

    return result


@router.get("/ai-research/{symbol}")
def ai_stock_research(
    symbol: str,
    company_name: str,
    db: Session = Depends(get_db)
):

    return research_stock(
        db=db,
        symbol=symbol,
        company_name=company_name
    )

# @router.get("/ai-research/{symbol}")
# def ai_stock_research(symbol: str):

#     try:

#         return research_stock(
#             symbol=symbol,
#             company_name="Tata Consultancy Services"
#         )

#     except RateLimitError:
#         logger.warning("Groq rate limit exceeded")

#         raise HTTPException(
#             status_code=429,
#             detail="AI service rate limit exceeded. Please try again later."
#         )

#     except (APITimeoutError, APIConnectionError):
#         logger.error("Groq connection or timeout error")

#         raise HTTPException(
#             status_code=503,
#             detail="AI service temporarily unavailable."
#         )

#     except InternalServerError:
#         logger.error("Groq server error")

#         raise HTTPException(
#             status_code=502,
#             detail="AI provider encountered a server error."
#         )

#     except AuthenticationError:
#         logger.exception("Groq authentication failed")

#         raise HTTPException(
#             status_code=500,
#             detail="AI provider configuration error."
#         )

#     except BadRequestError:
#         logger.exception("Invalid Groq request")

#         raise HTTPException(
#             status_code=502,
#             detail="AI provider rejected the request."
#         )

#     except Exception:
#         logger.exception("Unexpected stock research error")

#         raise HTTPException(
#             status_code=500,
#             detail="An unexpected error occurred."
#         )


@router.get("/test")
def get_stock(exchange:str):

    result = get_all_exchange(exchange)
 
    return result


