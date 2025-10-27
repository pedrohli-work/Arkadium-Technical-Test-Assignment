"""
SearchDialog: Page Object for Arkadium's in-site search component.

Accepts the input Locator opened via Header.open_search() and supports:
- Typing a query with debounce handling.
- Verifying a category appears in dialog suggestions.
- Navigating to the full results page and counting result cards.
- Clicking results and validating minimum results threshold.

Design notes:
- Prefer role/name/listbox semantics and testids; CSS is a fallback only.
- Public site content can change; methods are tolerant and log at INFO/DEBUG.
- We avoid hard failures on transient UI states and keep flows moving.

Implements robust fallbacks (listbox/dialog roles, data-testids).
"""


from __future__ import annotations

from typing import Optional
import os, re
from urllib.parse import urlparse
from playwright.sync_api import Page, Locator, expect
from utils.logger import get_logger
from utils.waits import (
    wait_for_network_idle,
    expect_visible,
    click_when_visible,
    wait_for_response,
)
from pages.base_page import BasePage

class SearchDialog(BasePage):
    """
    Encapsulates interactions with the search dialog/suggestions.

    Responsibilities:
      - Enter queries with a visual typing delay (helps video evidence).
      - Resolve the dialog container (role=dialog/listbox).
      - Assert a category appears (link/chip/text fallbacks).
      - Open a full results page and count visible cards (evidence).
    """

    def __init__(self, page: Page, input_locator: Locator) -> None:
        super().__init__(page)
        self.input = input_locator
        self.log = get_logger("ui.pages.search_dialog")

    # -------------- internals --------------

    def _dialog(self) -> Locator:
        """
        Return the container that holds the search results.

        Preference:
        1) role=dialog,
        2) role=listbox,
        3) generic ARIA dialog/listbox or a search-like testid.

        Note:
        We intentionally return a *first* match for stability in moving UIs.
        """
        dlg = self.page.get_by_role("dialog")
        if dlg.count() > 0:
            return dlg.nth(0)

        lb = self.page.get_by_role("listbox")
        if lb.count() > 0:
            return lb.nth(0)

        # Generic fallbacks: any ARIA dialog/listbox or a component with a likely test id.
        return self.page.locator("[role='dialog'], [role='listbox'], [data-testid*='search' i]").first

    def _results_items(self) -> Locator:
        """
        Return locators that represent individual result items.
        Common patterns: role=option (listbox), links, or buttons.
        """
        dlg = self._dialog()
        return dlg.locator("[role='option'], a, [role='link'], button")

    # -------------- public API --------------

    def clear(self) -> None:
        """
        Clear the search input.
        """
        self.log.debug("[SEARCH] clear input")
        expect_visible(self.input)
        self.input.fill("")

    def search_for(self, query: str, wait_idle_ms: int = 600, wait_api_substring: str | None = None) -> Locator:
        """
        Type a query into the already-open search input and wait for the dialog to appear.

        Args:
            query: The string to type into the search input.
            wait_idle_ms: Small settle period after typing to allow debounced rendering.
            wait_api_substring: (Reserved) optional hint for network waits; not required.

        Returns:
            The dialog/listbox container Locator, once visible.
        """
        self.log.info("[SEARCH] query='%s'", query)
        expect(self.input).to_be_visible(timeout=5000)

        self.input.click(timeout=5000)
        self.input.fill("")

        delay = int(os.getenv("TYPE_DELAY_MS", "90"))
        self.page.keyboard.type(query, delay=delay)

        self.page.wait_for_timeout(max(wait_idle_ms, 200))

        dialog = self._dialog()
        expect(dialog).to_be_visible(timeout=5000)
        return dialog
    
    def _slugify(self, text: str) -> str:
        """
        Convert a label like 'Crosswords Deluxe' to a URL-friendly slug 'crosswords-deluxe'.
        """
        s = re.sub(r"\s+", "-", text.strip().lower())
        s = re.sub(r"[^a-z0-9\-]", "", s)
        s = re.sub(r"-{2,}", "-", s).strip("-")
        return s


    def open_results_page(self, category: str, timeout: int = 8000) -> None:
        """
        Open the full search results page:

        Strategy:
        1) Click a "See all" affordance inside the dialog (if visible).
        2) Otherwise, focus the input and press Enter (may not change URL in SPA).
        3) If still not on a search path, navigate to /search/<slug>/ explicitly.

        Finally, assert that the URL either contains '/search' or the category label.
        """
        dialog = self._dialog()
        # The dialog might not be visible in some runs; don't hard-fail here.
        try:
            expect(dialog).to_be_visible(timeout=1500)
        except Exception:
            pass

        # 1) Try “See all” inside the dialog
        see_all = (
            dialog.get_by_test_id("see-all")
            .or_(dialog.get_by_role("link", name=re.compile(r"(?i)\bsee all\b")))
            .or_(dialog.get_by_role("button", name=re.compile(r"(?i)\bsee all\b")))
            .or_(dialog.get_by_text(re.compile(r"(?i)\bsee all\b")))
        )

        navigated = False
        try:
            if see_all and see_all.first.is_visible():
                with self.page.expect_navigation(timeout=timeout):
                    see_all.first.click()
                navigated = True
        except Exception:
            navigated = False

        # 2) If we didn't click “See all”, focus input and press Enter
        if not navigated:
            try:
                self.input.focus()
            except Exception:
                pass
            try:
                with self.page.expect_navigation(timeout=timeout):
                    self.input.press("Enter")
                navigated = True
            except Exception:
                # SPA might not change URL; still press Enter to update results view
                self.input.press("Enter")

        # 3) If still not on a search URL, fallback to canonical /search/<slug>/
        self.page.wait_for_load_state("domcontentloaded", timeout=timeout)
        parsed = urlparse(self.page.url)
        url_lc = self.page.url.lower()
        cat_lc = category.lower()

        if ("/search" not in parsed.path.lower()) and (cat_lc not in url_lc):
            self.log.debug("[SEARCH] Fallback to canonical /search/<slug>/ navigation.")
            slug = self._slugify(category)
            # get origin from the page to avoid hardcoding https://www.arkadium.com
            origin = self.page.evaluate("() => location.origin")
            self.page.goto(f"{origin}/search/{slug}/", wait_until="domcontentloaded")

        # Final URL assertion: either the word (case-insensitive) or /search/ in the path
        expect(self.page).to_have_url(re.compile(rf"(?:/search/|{re.escape(cat_lc)})", re.I), timeout=timeout)

    def count_result_cards(
        self,
        max_scrolls: int = 5,
        idle_ms: int = 250,
        strict_text: str | re.Pattern[str] | None = None,
    ) -> int:
        """
        Count result cards/links in the results view (best-effort evidence metric).

        Args:
            max_scrolls: How many scroll snapshots to take beyond the first.
            idle_ms: Small wait after each scroll to allow lazy content to render.
            strict_text: Optional string/regex to filter only items whose visible text
                        matches (e.g., r"\\bcrossword(s)?\\b").

        Returns:
            The number of distinct items observed (by href or text fallback).
        """
        total_seen: set[str] = set()

        # prepare matcher
        matcher: re.Pattern[str] | None = None
        if strict_text is not None:
            if isinstance(strict_text, str):
                matcher = re.compile(strict_text, re.I)
            else:
                matcher = re.compile(strict_text.pattern, re.I)

        def snapshot() -> None:
            selectors = [
                "[data-testid*='card'] a",
                "a.ark-ui-game-card",
                "a[href*='/games/']",
                "a[href*='/free-online-games/']",
                "section a",
            ]
            for sel in selectors:
                try:
                    loc = self.page.locator(sel)
                    n = loc.count()
                    for i in range(n):
                        ii = loc.nth(i)
                        try:
                            if not ii.is_visible():
                                continue
                            name = (ii.inner_text() or "").strip()
                            if matcher and not matcher.search(name):
                                continue
                            href = (ii.get_attribute("href") or "").strip()
                            key = href or name
                            if key:
                                total_seen.add(key)
                        except Exception:
                            continue
                except Exception:
                    continue

        snapshot()
        for _ in range(max_scrolls):
            self.page.mouse.wheel(0, 1400)
            if idle_ms:
                self.page.wait_for_timeout(idle_ms)
            snapshot()

        return len(total_seen)

    def expect_category_in_results(self, category: str, timeout: int = 6000) -> None:
        """
        Ensure that the given category appears in the search dialog.

        Strategy (in order):
        1) role=link whose accessible name STARTS with the category
            (to avoid false positives like "Penny Dell Crosswords"),
        2) category "chip" element (observed DOM class),
        3) generic visible text (first match).

        Rationale:
        Prioritizing 'starts with' reduces unintended matches when game titles
        include the category name.
        """
        self.log.info("[SEARCH] expect category in results: '%s'", category)

        dialog = self._dialog()
        expect(dialog).to_be_visible(timeout=timeout)

        # 1) role=link whose accessible name STARTS with the category (case-insensitive)
        name_regex = re.compile(rf"^{re.escape(category)}\b", re.I)
        candidate = dialog.get_by_role("link", name=name_regex).first
        try:
            expect(candidate).to_be_visible(timeout=timeout)
            self.log.info("[SEARCH] Found category via role=link+name start: %s", category)
            return
        except Exception:
            pass

        # 2) fallback: category "chip" element (observed DOM class)
        chip_text = re.compile(rf"\b{re.escape(category)}\b", re.I)
        chip = dialog.locator("div.styles_capitalize__ylW5E", has_text=chip_text).first
        try:
            expect(chip).to_be_visible(timeout=timeout)
            self.log.info("[SEARCH] Found category chip element: %s", category)
            return
        except Exception:
            pass

        # 3) last resort: generic visible text (pick the first match)
        any_text = dialog.get_by_text(re.compile(rf"\b{re.escape(category)}\b", re.I)).first
        expect(any_text).to_be_visible(timeout=timeout)
        self.log.info("[SEARCH] Found category by generic text (fallback): %s", category)

    def click_result_by_text(self, text: str, timeout: int = 5000) -> None:
        """
        Click the first result item containing the given text.

        Note:
            We intentionally rely on text contains (exact=False) to be resilient
            against small copy variations (punctuation/case).
        """
        self.log.info("[SEARCH] click result by text: '%s'", text)
        dialog = self._dialog()
        item = dialog.get_by_text(text, exact=False)
        click_when_visible(item, timeout=timeout)

    def expect_min_results(self, n: int = 1, timeout: int = 5000) -> None:
        """
        Assert that at least N result items are present.

        Implementation:
        - Waits for the first item to be visible (confirms the list is on-screen),
        - Reads the count once and asserts count >= N (best-effort).
        """
        self.log.debug("[SEARCH] expect at least %s results", n)
        items = self._results_items()
        # Ensure the first item appears, then check the count.
        expect(items.first).to_be_visible(timeout=timeout)
        count = items.count()
        assert count >= n, f"Expected at least {n} results; got {count}"
