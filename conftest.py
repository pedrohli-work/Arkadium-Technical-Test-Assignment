"""
Pytest bootstrap for Playwright UI tests.

Responsibilities:
- Prepare a clean workspace for test artifacts and HTML/JUnit reports.
- Load environment variables (.env) and expose a session-scoped configuration fixture (`env`).
- Launch a single Playwright browser per session and pre-create a storage state to persist cookie consent.
- Provide a fresh `BrowserContext` and `Page` per test with sensible defaults.
- Capture full-page screenshots on failure and store videos when enabled.
"""

from __future__ import annotations

import os
import shutil
import time
from pathlib import Path
from typing import Generator

import pytest
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page

from utils.logger import get_logger

logger = get_logger()

# STORAGE_DIR: Folder where storage state is saved and reused.
# CONSENT_STATE: Path to the persisted storage state JSON
STORAGE_DIR = Path("artifacts/storage")
STORAGE_DIR.mkdir(parents=True, exist_ok=True)
CONSENT_STATE = STORAGE_DIR / "consent.json"


def pytest_sessionstart(session: pytest.Session) -> None:
    """
    Initialize a clean workspace before any tests are collected or executed.
    """
    load_dotenv(override=False)
    print("PRESERVE_ARTIFACTS =", os.getenv("PRESERVE_ARTIFACTS"))

    preserve = (os.getenv("PRESERVE_ARTIFACTS", "0").strip() == "1")

    if not preserve:
        # Default: clean artifacts each run (CI-friendly)
        shutil.rmtree("artifacts", ignore_errors=True)

    os.makedirs("artifacts/videos", exist_ok=True)
    # logs / HTML report live here
    os.makedirs("reports", exist_ok=True)
    # persisted consent state
    STORAGE_DIR.mkdir(parents=True, exist_ok=True)


@pytest.fixture(scope="session")
def env() -> dict:
    """
    Load and expose environment-driven configuration for the test session.

    Returns:
        dict: A dictionary with the following keys:
            - BASE_URL (str): Root URL of the SUT. Defaults to https://www.arkadium.com.
            - BROWSER (str): Playwright browser name: 'chromium' | 'firefox' | 'webkit'.
            - HEADLESS (bool): Whether to run the browser in headless mode. Defaults to True.
            - SLOWMO_MS (int): Artificial slow motion delay per operation in milliseconds.
            - TIMEOUT (int): Default timeout (ms) for Playwright actions and navigation.
            - EVIDENCE (bool): If True, record videos and preserve additional artifacts.
            - BLOCK_3P (bool): If True, block selected third-party hosts and heavy resource types.

    Notes:
        Values are loaded from environment variables or a .env file (if present).
        This fixture is session-scoped to keep configuration consistent across tests.
    """
    load_dotenv(override=False)
    return {
        "BASE_URL": os.getenv("BASE_URL", "https://www.arkadium.com").rstrip("/"),
        "BROWSER": os.getenv("BROWSER", "chromium"),
        "HEADLESS": os.getenv("HEADLESS", "true").lower() == "true",
        "SLOWMO_MS": int(os.getenv("SLOWMO_MS", "0")),
        "TIMEOUT": int(os.getenv("TIMEOUT", "8000")),
        "EVIDENCE": os.getenv("EVIDENCE", "0") == "1",
        "BLOCK_3P": os.getenv("BLOCK_3P", "0") == "1",
    }


@pytest.fixture(scope="session")
def browser(env: dict) -> Generator[Browser, None, None]:
    """
    Launch a single Playwright browser instance for the entire test session and prepare a consented storage state.
    """
    # lazy import keeps startup light
    from pages.header import Header

    with sync_playwright() as p:
        browser_name = env["BROWSER"]
        browser_type = getattr(p, browser_name)
        channel = os.getenv("BROWSER_CHANNEL")

        launch_kwargs = {
            "headless": env["HEADLESS"],
            "slow_mo": env["SLOWMO_MS"],
        }
        if channel:
            launch_kwargs["channel"] = channel

        b = browser_type.launch(**launch_kwargs)
        try:
            # Persist cookie consent once per session
            if not CONSENT_STATE.exists():
                ctx = b.new_context()
                pg = ctx.new_page()
                pg.goto(env["BASE_URL"] + "/", wait_until="domcontentloaded")
                
                try:
                    Header(pg)._dismiss_cookies_if_present()
                    # Defensive: ensure Quantcast container is gone before saving the state
                    banner = pg.locator("#qc-cmp2-container").first
                    try:
                        # If the banner exists, assert it is hidden (do not fail if not found)
                        if banner.count() > 0:
                            banner.wait_for(state="hidden", timeout=1500)
                    except Exception:
                        # Best effort only; we still persist state either way
                        pass
                except Exception:
                    # Never block session startup due to consent handling
                    pass

                ctx.storage_state(path=str(CONSENT_STATE))
                ctx.close()
                logger.info("[CONSENT] storage_state saved to %s", CONSENT_STATE)

            yield b
        finally:
            # Always close the browser even if an early failure occurred
            try:
                b.close()
            except Exception:
                pass


@pytest.fixture(scope="function")
def context(browser: Browser, env: dict) -> Generator[BrowserContext, None, None]:
    """
    Provide a fresh, isolated BrowserContext per test.
    """

    ctx_kwargs = {
        "viewport": {"width": 1440, "height": 900},
        "record_video_dir": "artifacts/videos" if env["EVIDENCE"] else None,
        "storage_state": str(CONSENT_STATE) if CONSENT_STATE.exists() else None,
    }
    # Remove None values to avoid Playwright complaining
    ctx_kwargs = {k: v for k, v in ctx_kwargs.items() if v is not None}

    os.makedirs("artifacts/storage", exist_ok=True)
    ctx = browser.new_context(**ctx_kwargs)

    if env["BLOCK_3P"]:
        third_party_hosts = (
            "googletagmanager.com",
            "google-analytics.com",
            "doubleclick.net",
            "facebook.net",
            "scorecardresearch.com",
            "adsystem.com",
            "adservice.google.com",
            "taboola.com",
            "criteo.com",
            "quantserve.com",
        )
        # do NOT block css
        resource_types_to_abort = {"media", "font"}

        def _should_abort(route):
            req = route.request
            url = req.url
            try:
                if any(h in url for h in third_party_hosts):
                    return True
                if req.resource_type in resource_types_to_abort:
                    return True
            except Exception:
                # On any inspection error, default to continuing
                return False
            return False

        def _router(route):
            try:
                if _should_abort(route):
                    return route.abort()
            except Exception:
                # If custom logic failed, continue request to avoid breaking navigation
                pass
            return route.continue_()

        ctx.route("**/*", _router)

    try:
        yield ctx
    finally:
        try:
            ctx.close()
        except Exception:
            pass


@pytest.fixture(scope="function")
def page(context: BrowserContext, env: dict) -> Generator[Page, None, None]:
    """
    Create a new Page for the current test with default timeouts and failure snapshotting.
    """
    pg = context.new_page()
    pg.set_default_timeout(env["TIMEOUT"])
    pg.set_default_navigation_timeout(env["TIMEOUT"])

    # The makereport hook will set pg.test_failed and pg.test_name
    yield pg

    try:
        if getattr(pg, "test_failed", False) and not pg.is_closed():
            # Include test name (if present) and timestamp in the artifact name
            test_name = getattr(pg, "test_name", "test")
            safe_name = "".join(c if c.isalnum() or c in ("-", "_") else "_" for c in test_name)
            path = f"artifacts/{safe_name}_{int(time.time())}.png"
            try:
                pg.screenshot(path=path, full_page=True)
                logger.info("[ARTIFACT] Failure screenshot saved to %s", path)
            except Exception as exc:  # noqa: BLE001
                logger.warning("[ARTIFACT] Failed to capture screenshot: %s", exc)
    except Exception:
        # Never let teardown exceptions hide the real test failure
        pass


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    """
    After each test phase, annotate the `page` fixture (if present) with a boolean `test_failed`.
    Also record the pytest item name for artifact filenames.
    """
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call":
        pg = item.funcargs.get("page", None)
        if pg:
            # flag used by page teardown to decide on screenshot
            setattr(pg, "test_failed", bool(rep.failed))
            # store the test name for readable artifact filenames
            try:
                setattr(pg, "test_name", item.name)
            except Exception:
                pass

