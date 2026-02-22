import uvicorn
from fastapi import FastAPI
from src.api.routes import router
from src.services.ml_service import load_model
from fastapi.middleware.cors import CORSMiddleware



app = FastAPI()

app.add_middleware(
    CORSMiddleware, 
    allow_origins = ['*'],
    allow_credentials = ['*'],
    allow_methods = ['*'], 
    allow_headers = ['*']
)

# Include the routes from src/api/routes.py
app.include_router(router)

# --- Application Startup Event ---
@app.on_event("startup")
async def startup_event():
    # model loading once when the server 
    app.state.model = load_model()

if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
