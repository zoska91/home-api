from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}

def run() -> None:
    uvicorn.run("home_api.main:app", reload=True, port=9000)