from fastapi import APIRouter
from services.market_service import get_market_data_service

router = APIRouter()


@router.get("/data")
def get_market_data(symbol: str, period: str = "6mo"):
    data = get_market_data_service(symbol, period)
    return {"data": data}
