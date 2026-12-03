from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Configure structured logging
import logging
from app.core.logger import logger, setup_logger, set_request_id

# Set up logging
setup_logger(name="cobalt-workbench", level=logging.INFO, output="stderr", format_json=True)

# Log startup
logger.info("Cobalt Workbench API starting up with structured logging")

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Log application startup
    logger.info("Cobalt Workbench starting up")
    yield
    # Log application shutdown
    logger.info("Cobalt Workbench shutting down")


def create_app() -> FastAPI:
    app = FastAPI(
        title="Cobalt Workbench API",
        description="Node.js ESM developer tooling: import cache, import maps, package resolution",
        version="1.0.0",
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/health")
    def health_check():
        return {"status": "ok", "service": "cobalt-workbench"}

    return app


app = create_app()

# Log that structured logging is initialized
logger.info("Structured logging initialized for Cobalt Workbench API")
