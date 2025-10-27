"""
BasePage: shared utilities for all Arkadium Page Objects.

Provides:
- Navigation with optional 'networkidle' wait.
- Locator wrappers (by_role, by_text, css) for consistent query style.
- Safe actions (click_by_role/text, type_into) with flake-resistant waits.
- Common assertions (visible text, hidden CSS, URL contains, count ≥ N).
- Network idle and other wait utilities.

Notes:
- Names and signatures are intentionally stable (consumed by tests/POMs).
- Helpers are thin wrappers over Playwright to keep behavior explicit.
- Use text/role-based locators first; fall back to CSS only when needed.

Acts as the superclass for HomePage, SearchDialog, etc.
"""

from __future__ import annotations

from typing import Pattern, Union
import re
from playwright.sync_api import Page, Locator, expect

from utils.logger import get_logger
from utils.waits import (
    wait_for_network_idle,
    expect_visible,
    expect_hidden,
    click_when_visible,
    fill_and_confirm_value,
)

NameLike = Union[str, Pattern[str]]


class BasePage:
    """
    Common helpers for all pages/components.

    This base class centralizes:
      - Navigation with optional idle waits,
      - Ergonomic locator accessors (role/text/css),
      - Flake-resistant actions (click/type with visibility checks),
      - Common assertions used across multiple page objects.

    It does not alter Playwright defaults beyond explicit waits/logging.
    """

    def __init__(self, page: Page) -> None:
        self.page = page
        self.log = get_logger("ui.pages.base_page")

    # ---------- Navigation ----------

    def goto(self, url: str, wait: str = "domcontentloaded", idle_after_ms: int = 0) -> None:
        """
        Navigate to `url` and optionally wait for a brief network idle.

        Args:
            url: Absolute or relative URL to open.
            wait: Playwright load-state to wait for ("domcontentloaded" by default).
            idle_after_ms: If > 0, perform a best-effort 'networkidle' wait for this many ms.

        Note:
            'networkidle' is best-effort and will not fail the test if not reached.
        """
        self.log.info("[NAV] %s", url)
        self.page.goto(url, wait_until=wait)
        # Optional post-navigation settle period for dynamic pages
        if idle_after_ms > 0:
            wait_for_network_idle(self.page, timeout=idle_after_ms)

    # ---------- Locator helpers ----------

    def by_role(self, role: str, name: NameLike) -> Locator:
        """
        Return a locator by accessible role + name (preferred).
        Use this over CSS for stability and accessibility alignment.
        """
        return self.page.get_by_role(role, name=name)

    def by_text(self, text: NameLike, exact: bool = False) -> Locator:
        """
        Return a locator by visible text.
        Use `exact=True` only when needed; prefer regex patterns for flexibility.
        """
        return self.page.get_by_text(text, exact=exact)

    def css(self, selector: str) -> Locator:
        """
        Return a locator by CSS (fallback).
        Use CSS when role/text are insufficient or for complex structural queries.
        """
        return self.page.locator(selector)

    # ---------- Safe actions ----------

    def click_by_role(self, role: str, name: NameLike, timeout: int = 5000) -> None:
        """
        Click an element identified by role+name when visible and enabled.
        """
        loc = self.by_role(role, name)
        self.log.debug("[CLICK role=%s name=%s]", role, name)
        click_when_visible(loc, timeout=timeout)

    def click_text(self, text: NameLike, exact: bool = False, timeout: int = 5000) -> None:
        """
        Click an element identified by visible text.
        """
        loc = self.by_text(text, exact=exact)
        self.log.debug("[CLICK text=%s exact=%s]", text, exact)
        click_when_visible(loc, timeout=timeout)

    def type_into(self, locator: Locator, value: str, timeout: int = 5000) -> None:
        """
        Fill an input and confirm its value (anti-flake).

        Rationale:
            Some inputs perform client-side formatting/validation; confirming
            the value eliminates brief desynchronization windows.
        """
        self.log.debug("[FILL] value='%s' on %s", value, locator)
        fill_and_confirm_value(locator, value, timeout=timeout)

    # ---------- Assertion helpers ----------

    def expect_visible_text(self, text: NameLike, exact: bool = False, timeout: int = 5000) -> Locator:
        """
        Assert that a text is visible and return its locator.
        """
        self.log.debug("[EXPECT VISIBLE TEXT] text='%s' exact=%s", text, exact)
        loc = self.by_text(text, exact=exact)
        expect_visible(loc, timeout=timeout)
        return loc

    def expect_hidden_css(self, selector: str, timeout: int = 5000) -> None:
        """
        Assert that a selector is hidden (typical for spinners/overlays).
        """
        self.log.debug("[EXPECT HIDDEN] selector='%s'", selector)
        expect_hidden(self.page.locator(selector), timeout=timeout)

    def expect_url_contains(self, snippet: str, timeout: int = 8000) -> None:
        """
        Assert that the current URL contains `snippet` (case-insensitive).

        Note:
            Uses a compiled regex instead of a Python callable because
            Playwright's `to_have_url` expects a string or regex, not a function.
        """
        pattern = re.compile(re.escape(snippet), re.I)
        expect(self.page).to_have_url(pattern, timeout=timeout)

    def expect_count_at_least(self, locator: Locator, at_least: int = 1, timeout: int = 5000) -> None:
        """
        Assert that there are at least `at_least` elements matched by `locator`.

        Note:
            Playwright's `to_have_count` expects an exact number; this helper waits for the
            (at_least-1)-th element to be visible (when at_least >= 1) and then asserts count ≥ at_least.
            This combines a "content is on screen" check with a quick cardinality sanity check.
        """
        self.log.debug("[EXPECT COUNT >=] at_least=%s for %s", at_least, locator)
        if at_least > 0:
            expect(locator.nth(at_least - 1)).to_be_visible(timeout=timeout)
        count = locator.count()
        assert count >= at_least, f"Expected at least {at_least} elements; got {count}"

    # ---------- Page waits ----------

    def wait_idle(self, timeout: int = 5000) -> None:
        """
        Wait for a brief 'networkidle' period (useful after actions that load content).

        Note:
            This is a best-effort stabilization step and does not fail the test if
            the network never reaches idle within the given timeout.
        """
        self.log.debug("[WAIT IDLE] timeout=%s", timeout)
        wait_for_network_idle(self.page, timeout=timeout)
