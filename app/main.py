from fastapi import FastAPI

from app.api.routes import router

app = FastAPI(title="Advanced Doc RAG API", version="1.0.0")

app.include_router(router, prefix="/api/v1")


@app.get("/")
async def root():
    return {"message": "Advanced Doc RAG API is running"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8001)
