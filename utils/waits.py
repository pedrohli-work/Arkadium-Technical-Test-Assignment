"""
Utility waits and interaction helpers layered on Playwright's sync API.

These helpers:
- Wrap common assertions (visibility, hidden) with consistent logging.
- Offer tolerant waits (e.g., "networkidle" best-effort) that do not fail tests.
- Provide small quality-of-life functions (retry, fill-and-confirm) to reduce flakes.

All functions keep behavior explicit: if they assert, they will raise Playwright
assertion errors; if they are "best effort", they log and continue.

Notes:
- Names and signatures are stable by design (used across POMs/tests).
- Internal guards below are conservative and do not change external behavior.
"""

from __future__ import annotations

from typing import Callable, Optional
import time
from playwright.sync_api import Page, Locator, Response, expect
from utils.logger import get_logger


log = get_logger()


def wait_for_network_idle(page: Page, timeout: int = 5000) -> None:
    """
    Best-effort wait for the page to reach the 'networkidle' state.
    """
    try:
        if page.is_closed():
            # Page already gone; nothing to wait for.
            return
    except Exception:
        # If querying state fails, proceed with the best-effort wait.
        pass

    try:
        log.debug("wait_for_network_idle(timeout=%s)", timeout)
        page.wait_for_load_state("networkidle", timeout=timeout)
    except Exception as exc:
        # Do not fail tests on a best-effort helper; log and continue.
        log.debug("Network idle not reached within %s ms (continuing): %s", timeout, exc)


def expect_visible(locator: Locator, timeout: int = 5000) -> Locator:
    """
    Assert that `locator` becomes visible within `timeout` and return it.

    Use this in fluent chains, e.g.:
        expect_visible(page.get_by_role("button", name="Search")).click()

    Args:
        locator: Target element locator.
        timeout: Maximum time (ms) to wait for visibility.

    Returns:
        The same locator, after a successful visibility assertion.
    """

    log.debug("expect_visible(%s, timeout=%s)", locator, timeout)
    expect(locator).to_be_visible(timeout=timeout)
    return locator


def expect_hidden(locator: Locator, timeout: int = 5000) -> Locator:
    """
    Assert that `locator` is hidden or detached within `timeout`, then return it.

    Useful for spinners, overlays, and dismissible banners.

    Args:
        locator: Target element locator.
        timeout: Maximum time (ms) to wait for the hidden state.

    Returns:
        The same locator, after a successful hidden assertion.
    """

    log.debug("expect_hidden(%s, timeout=%s)", locator, timeout)
    expect(locator).to_be_hidden(timeout=timeout)
    return locator


def click_when_visible(locator: Locator, timeout: int = 5000) -> None:
    """
    Click `locator` after asserting it is both visible and enabled.
    """
    log.debug("click_when_visible(%s, timeout=%s)", locator, timeout)
    expect(locator).to_be_visible(timeout=timeout)
    expect(locator).to_be_enabled(timeout=timeout)
    # Ensure the click itself respects the same timeout budget.
    locator.click(timeout=timeout)


def fill_and_confirm_value(locator: Locator, value: str, timeout: int = 5000) -> None:
    """
    Fill an input and confirm the value to reduce race conditions.
    """
    log.debug("fill_and_confirm_value(%s, value='%s', timeout=%s)", locator, value, timeout)
    expect(locator).to_be_visible(timeout=timeout)
    locator.fill(value)
    # For masked/JS-controlled inputs, Playwright waits for the final committed value.
    expect(locator).to_have_value(value, timeout=timeout)


def wait_until_text(page: Page, text: str, exact: bool = False, timeout: int = 5000) -> Locator:
    """
    Wait until a node containing `text` is visible and return its locator.
    """
    log.debug("wait_until_text(text='%s', exact=%s, timeout=%s)", text, exact, timeout)
    loc = page.get_by_text(text, exact=exact)
    # Tip: if you need to scope this to a container, call it via container.get_by_text(...)
    expect(loc).to_be_visible(timeout=timeout)
    return loc


def wait_for_selector_detached(page: Page, selector: str, timeout: int = 5000) -> None:
    """
    Wait until a CSS selector is detached from the DOM.
    """
    log.debug("wait_for_selector_detached(selector='%s', timeout=%s)", selector, timeout)
    try:
        page.wait_for_selector(selector, state="detached", timeout=timeout)
    except Exception as exc:
        # Provide context on failure, then re-raise to keep the same external behavior.
        log.debug("Selector not detached within %s ms: %s", timeout, exc)
        raise


def wait_for_response(
    page: Page,
    url_or_predicate: str | Callable[[Response], bool],
    timeout: int = 10000,
) -> Response:
    """
    Wait for a specific network response and return it.
    """
    log.debug("wait_for_response(url_or_predicate=%s, timeout=%s)", url_or_predicate, timeout)

    if isinstance(url_or_predicate, str):
        needle = url_or_predicate.strip().lower()
        def predicate(resp: Response) -> bool:
            try:
                return needle in (resp.url or "").lower()
            except Exception:
                return False
    else:
        predicate = url_or_predicate

    resp = page.wait_for_response(predicate, timeout=timeout)
    log.debug("response: %s | status=%s", resp.url, resp.status)
    return resp


def retry(
    action: Callable[[], None],
    attempts: int = 3,
    on_error: Optional[Callable[[Exception, int], None]] = None,
) -> None:
    """
    Execute `action` with a small retry budget; raise the last error if all attempts fail.
    """
    if attempts < 1:
        raise ValueError("attempts must be >= 1")

    last_err: Optional[Exception] = None
    for i in range(1, attempts + 1):
        try:
            log.debug("retry attempt %s/%s for %s", i, attempts, action)
            action()
            return
        except Exception as exc:
            last_err = exc
            if on_error:
                try:
                    on_error(exc, i)
                except Exception:
                    # do not let error hooks mask the original failure
                    pass
            log.debug("retry failed attempt %s: %s", i, exc)
            # tiny linear backoff to help transient UI conditions
            if i < attempts:
                time.sleep(0.2 * i)
    assert last_err is not None
    raise last_err
