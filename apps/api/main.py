
import engine_import
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.market import router as market_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"status": "TradPlat API running"}

app.include_router(market_router, prefix="/market")