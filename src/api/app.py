from fastapi import FastAPI
from src.api.routes import router
from src.ml.inference import load_local_model

def create_app(model_path: str) -> FastAPI:
    app = FastAPI(title="Cross-Cloud ML API")
    model = load_local_model(model_path)
    router.model = model
    app.include_router(router)
    return app

app = create_app("artifacts/model.pkl")
