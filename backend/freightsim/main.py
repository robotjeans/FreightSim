from fastapi import FastAPI

app = FastAPI(
    title="FreightSim API",
    description="Persistent trucking economy simulator",
    version="0.1.0",
)


@app.get("/health")
async def health() -> dict[str, str]:
    return {
        "status": "healthy",
        "service": "freightsim-api",
    }