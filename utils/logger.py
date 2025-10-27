"""
Centralized logging setup for UI tests.

- If `logging.ini` exists in the project root, configure logging from it.
- Otherwise, fall back to a sane console-only `basicConfig`.
- Ensure the `reports/` directory exists so file handlers declared in `logging.ini`
  (e.g., reports/automation.log) do not fail on startup.
- Allow overriding the root log level via the environment variable `LOG_LEVEL`
  (e.g., LOG_LEVEL=DEBUG) without changing the INI file.

Usage:
    from utils.logger import get_logger
    log = get_logger()                  # 'ui' logger
    test_log = get_logger("tests.search")
"""

from __future__ import annotations

import logging
import logging.config
import os
from functools import lru_cache
from typing import Optional
import sys


def _level_from_env(default: int = logging.INFO) -> int:
    """
    Resolve a logging level from the environment variable `LOG_LEVEL`.

    Accepts:
      - Standard names: DEBUG, INFO, WARNING, ERROR, CRITICAL (case-insensitive)
      - Numeric values: e.g., 10, 20, 30...

    If `LOG_LEVEL` is unset or invalid, returns `default`.
    """
    raw = os.getenv("LOG_LEVEL", "").strip()
    if not raw:
        return default

    # 1) numeric (e.g., "20")
    if raw.isdigit():
        try:
            return int(raw)
        except Exception:
            return default

    # 2) named level
    lvl = getattr(logging, raw.upper(), None)
    if isinstance(lvl, int):
        return lvl

    # 3) invalid → fall back to default (no hard failure)
    return default


@lru_cache(maxsize=1)
def _configure_logging() -> None:
    """
    Configure project logging once per process.

    Order of precedence:
      1) If `logging.ini` exists, apply it via `fileConfig`.
      2) Else, fall back to console-only `basicConfig`.

    Additionally:
      - Ensure `reports/` exists (file handlers may target it).
      - If LOG_LEVEL is set, override the root level (useful in CI).
    """
    os.makedirs("reports", exist_ok=True)

    config_file = "logging.ini"
    env_level_raw = os.getenv("LOG_LEVEL", "").strip()
    level = _level_from_env(default=logging.INFO)

    if os.path.exists(config_file):
        try:
            # Provide 'sys' to INI for StreamHandler args=(sys.stdout,)
            logging.config.fileConfig(
                config_file,
                disable_existing_loggers=False,
                defaults={"sys": sys},
            )
        except Exception:
            # Malformed or incompatible INI → use a sane console fallback
            logging.basicConfig(
                level=level,
                format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S",
            )
        else:
            # Only override root level if LOG_LEVEL is explicitly set in env
            if env_level_raw:
                logging.getLogger().setLevel(level)
    else:
        logging.basicConfig(
            level=level,
            format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )


def get_logger(name: Optional[str] = "ui") -> logging.Logger:
    """
    Return a configured logger instance.

    Args:
        name: Logger name to retrieve. Defaults to "ui".
              Use dotted names (e.g., "ui.pages.header") to leverage hierarchical configs.

    Returns:
        A `logging.Logger` configured per `logging.ini` or the fallback console format.
    """
    _configure_logging()  # idempotent due to @lru_cache(1)
    return logging.getLogger(name or "ui")
