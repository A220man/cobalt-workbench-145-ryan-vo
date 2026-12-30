"""
Structured logging module for Cobalt Workbench.

Provides JSON-formatted structured logs with configurable log levels.
All log output includes a timestamp, level, logger name, and message.
"""

import json
import logging
import sys
from typing import Any, Dict


class JsonFormatter(logging.Formatter):
    """Formatter that outputs log records as JSON objects."""

    def format(self, record: logging.LogRecord) -> str:
        """Format a log record as a JSON string."""
        log_entry: Dict[str, Any] = {
            "timestamp": self.formatTime(record, datefmt="%Y-%m-%dT%H:%M:%S%z"),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }

        # Include extra fields if present
        if hasattr(record, "extra") and record.extra:
            log_entry.update(record.extra)

        # Include exception info if present
        if record.exc_info:
            log_entry["exception"] = self.formatException(record.exc_info)

        # Include stack info if present
        if record.stack_info:
            log_entry["stack"] = self.formatStack(record.stack_info)

        return json.dumps(log_entry, sort_keys=True)


def setup_logger(
    name: str = "cobalt-workbench",
    level: int = logging.INFO,
    output: str = "stderr",
    format_json: bool = True,
) -> logging.Logger:
    """Set up and configure a structured logger.

    Args:
        name: Logger name
        level: Logging level
        output: Output stream ("stderr" or "stdout")
        format_json: Whether to use JSON format (True) or plain text (False)

    Returns:
        Configured logging.Logger instance
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Avoid adding multiple handlers if logger already configured
    if logger.handlers:
        return logger

    # Determine output stream
    if output == "stderr":
        stream = sys.stderr
    else:
        stream = sys.stdout

    handler = logging.StreamHandler(stream)
    handler.setLevel(level)

    if format_json:
        formatter = JsonFormatter()
    else:
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )

    handler.setFormatter(formatter)
    logger.addHandler(handler)

    # Also propagate to root logger for consistency
    logger.propagate = True

    return logger


# Pre-configured logger instance
logger = setup_logger()

# Convenience functions for common structured log fields
def log_info(
    message: str,
    **extra: Any,
) -> None:
    """Log an info message with extra structured fields."""
    logger.info(message, extra={"structured": extra})


def log_debug(
    message: str,
    **extra: Any,
) -> None:
    """Log a debug message with extra structured fields."""
    logger.debug(message, extra={"structured": extra})


def log_warning(
    message: str,
    **extra: Any,
) -> None:
    """Log a warning message with extra structured fields."""
    logger.warning(message, extra={"structured": extra})


def log_error(
    message: str,
    **extra: Any,
) -> None:
    """Log an error message with extra structured fields."""
    logger.error(message, extra={"structured": extra})


def log_critical(
    message: str,
    **extra: Any,
) -> None:
    """Log a critical message with extra structured fields."""
    logger.critical(message, extra={"structured": extra})


# Request ID tracking for distributed tracing
import threading

_request_id: threading.local = threading.local()


def set_request_id(request_id: str) -> None:
    """Set the current request ID for distributed tracing."""
    _request_id.request_id = request_id


def get_request_id() -> str | None:
    """Get the current request ID, or None if not set."""
    return getattr(_request_id, "request_id", None)


# Add request ID to log records via filter
class RequestIdFilter(logging.Filter):
    """Filter that adds the current request ID to log records."""

    def filter(self, record: logging.LogRecord) -> int:
        record.request_id = get_request_id()
        return 1


# Add the filter to the root logger so all logs include request_id
root_logger = logging.getLogger()
if not any(isinstance(f, RequestIdFilter) for f in root_logger.filters):
    root_logger.addFilter(RequestIdFilter())


def set_log_level(name: str = "cobalt-workbench", level: int = logging.INFO) -> None:
    """Set the logging level for a named logger at runtime.

    Args:
        name: Logger name
        level: Logging level (e.g., logging.DEBUG, logging.INFO, logging.WARNING, logging.ERROR, logging.CRITICAL)
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)
    for handler in logger.handlers:
        handler.setLevel(level)
