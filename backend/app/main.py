from contextlib import asynccontextmanager
from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware
import asyncio
import logging

from app.core.logger import logger, setup_logger
from app.api import router, maps_router, dirs_router, transpile_router

# Set up structured logging
setup_logger(name="cobalt-workbench", level=logging.INFO, output="stderr", format_json=True)

# Global state for WebSocket log subscribers
_log_subscribers: set = set()


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Log application startup
    logger.info("Cobalt Workbench starting up")
    
    # Start the log push loop
    push_task = asyncio.create_task(_push_logs_loop())
    
    yield
    
    # Log application shutdown
    logger.info("Cobalt Workbench shutting down")
    
    push_task.cancel()
    try:
        await push_task
    except asyncio.CancelledError:
        pass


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

    @app.websocket("/ws/logs")
    async def websocket_logs(websocket: WebSocket):
        await websocket.accept()
        _log_subscribers.add(websocket)
        try:
            while True:
                await websocket.receive_text()
        except Exception:
            pass
        finally:
            _log_subscribers.discard(websocket)

    app.include_router(transpile_router)
    app.include_router(dirs_router)
    app.include_router(maps_router)
    app.include_router(router)

    return app


async def _push_logs_loop():
    """Periodically push log entries to WebSocket subscribers."""
    while True:
        await asyncio.sleep(0.5)
        # Use the cobalt-workbench logger since handlers are attached there,
        # not the root logger (setup_logger sets propagate=True on the named logger)
        for handler in logging.getLogger('cobalt-workbench').handlers:
            if hasattr(handler, 'buffer') and handler.buffer:
                for record in handler.buffer:
                    try:
                        log_entry = {
                            "timestamp": record.created * 1000,
                            "level": record.levelname,
                            "message": record.getMessage(),
                        }
                        disconnected = set()
                        for ws in list(_log_subscribers):
                            try:
                                await ws.send_json(log_entry)
                            except Exception:
                                disconnected.add(ws)
                        _log_subscribers -= disconnected
                    except Exception:
                        pass


app = create_app()

# Log that structured logging is initialized
logger.info("Structured logging initialized for Cobalt Workbench API")
