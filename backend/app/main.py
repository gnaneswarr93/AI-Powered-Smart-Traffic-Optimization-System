from fastapi import FastAPI

from fastapi.middleware.cors import (
    CORSMiddleware
)

from app.routes.traffic import (
    router as traffic_router
)

from app.routes.websocket import (
    router as websocket_router
)

app = FastAPI()

app.add_middleware(

    CORSMiddleware,

    allow_origins=["*"],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],
)

app.include_router(
    traffic_router
)

app.include_router(
    websocket_router
)

@app.get("/")

async def home():

    return {

        "message":
        "AI Smart Traffic System Running"
    }