from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.api import agents
from dotenv import load_dotenv


@asynccontextmanager
async def lifespan(app: FastAPI):
    # STARTUP
    print("Starting application...")
    
    # Init env
    load_dotenv()  # load variables 

    # # Create orchestrator that can use several models
    # orchestrator = MultiAgentOrchestrator(model_registry=model_registry)

    # # Store shared services in app.state
    # app.state.model_registry = model_registry
    # app.state.orchestrator = orchestrator

    yield

    # SHUTDOWN
    print("Shutting down application...")
    # Example: cleanup
    # await app.state.db.close()

app = FastAPI(
    # title=settings.app_name,
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    # allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(agents.router)
# app.include_router(experiments.router)


@app.get("/")
async def root():
    return {
        "message": "Multi-LLM research backend is running",
        "docs": "/docs",
    }