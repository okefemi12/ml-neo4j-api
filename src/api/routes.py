from fastapi import APIRouter, HTTPException, Request
from src.models.schemas import PredictionRequest, PredictionResponse
from src.services.ml_service import make_prediction

router = APIRouter()
#Just two routes for testing 
@router.get("/")
async def health_check():
    return {"status": "API is running. Awaiting ML model integration."}

@router.post("/predict", response_model=PredictionResponse)
async def predict(request: Request, payload: PredictionRequest):
    try:
        model = request.app.state.model
        result = make_prediction(model, payload.dict())
        return PredictionResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))