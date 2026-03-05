from fastapi import FastAPI
from interface.api.v1.routes import router as api_router

app = FastAPI()
# add commit 1045
@app.get("/")
def root():
    return {"message": "FastAPI up"}
@app.get("/health")
def health():
    return {"status": "ok"}
app.include_router(api_router, prefix="/api/v1/iam")

