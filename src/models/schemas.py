from pydantic import BaseModel

class PredictionRequest(BaseModel):
    feature_1: str
    feature_2: float
    feature_3: int = 0  

class PredictionResponse(BaseModel):
    prediction: float
    confidence: float
    status: str