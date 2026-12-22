import logging
from datetime import datetime
from pathlib import Path

def setup_logging(log_level: str = "INFO") -> None:
    # Create a logs/ directory if it doesn't exist
    log_dir = Path("logs")
    log_dir.mkdir(exist_ok=True)

    # Generate a unique filename for each startup
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    log_file = log_dir / f"app_{timestamp}.log"

    log_format = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s:%(lineno)d | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # 1. Console Handler (prints to terminal)
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(log_format)

    # 2. File Handler (creates a new file every run)
    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_handler.setFormatter(log_format)

    # Configure the root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(log_level.upper())

    # Prevent duplicate logs if setup_logging() is called twice
    if not root_logger.handlers:
        root_logger.addHandler(console_handler)
        root_logger.addHandler(file_handler)

    # Silence noisy third-party INFO logs
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("google_genai").setLevel(logging.WARNING)
    logging.getLogger("httpx2").setLevel(logging.WARNING)