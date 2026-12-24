from pathlib import Path
from fastapi import Depends, FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from backend.auth import require_user
from backend.predictor import predict_price

app = FastAPI()
web = Path(__file__).resolve().parents[1] / "frontend"


class Home(BaseModel):
    area: int = Field(gt=0, le=100000)
    bedrooms: int = Field(ge=0, le=50)


@app.get("/health")
def health():
    return {"status": "ok", "version": "1.0"}


@app.post("/predict")
def predict(home: Home, user_id: str = Depends(require_user)):
    return {"price": predict_price(home.area, home.bedrooms)}


app.mount("/", StaticFiles(directory=web, html=True), name="web")
