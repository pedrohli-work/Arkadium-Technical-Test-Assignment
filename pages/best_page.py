"""
BestPage: Page Object Model for the '/free-online-games/best/' section.

Responsibilities:
- Collect visible game titles, even across lazy-load or “Show more” buttons.
- Handle alternate layouts (data-testids, class-based cards, or anchors).
- Offer two granularities:
    * collect_all_titles(): exhaustive scroll+click across entire page
      (useful for evidence and broad coverage).
    * collect_primary_grid_titles(): only the main grid, ignoring “Recommended”
      clusters (closer to the user-visible ‘Best’ grid).

Design notes:
- Prioritize role/text/testid selectors; fall back to CSS only when needed.
- Be defensive with visibility checks and `.count()`—public sites change frequently.
- Do not raise on transient DOM read failures; prefer logging and continue.
"""

from __future__ import annotations

import re
from typing import List, Iterable

from playwright.sync_api import Page, Locator, expect
from utils.logger import get_logger


class BestPage:
    """Utilities to navigate and scrape the 'Best' page with minimal flakiness."""
    def __init__(self, page: Page) -> None:
        self.page = page
        self.log = get_logger("ui.pages.best_page")

    def _candidate_card_locators(self, scope: Locator | Page) -> Iterable[Locator]:
        """
        Return a sequence of locators that likely represent game cards/links.
        Order matters: start with the most specific patterns, then relax.
        """
        yield scope.locator("[data-testid='game-card'] a")
        yield scope.locator("a:has(.ark-ui-game-card)")
        yield scope.locator(".ark-ui-game-card a")
        yield scope.locator("a[href*='/games/']")
        yield scope.locator("a[href*='/free-online-games/']")
        yield scope.locator("main a")

    def _text_from_link(self, a: Locator) -> str:
        """
        Extract a human-readable title for a game card/link.

        Strategy (in order):
        1) inner text of a specific title node (data-testid includes 'title'),
        2) link's visible inner_text,
        3) semantic attributes: aria-label, title (fallback).
        """
        # 1) specific title node (if present)
        try:
            title = a.locator("[data-testid*='title' i]").first
            if title.count() > 0:
                t = (title.inner_text() or "").strip()
                if t:
                    return t
        except Exception:
            pass

        # 2) link's own text
        try:
            t = (a.inner_text() or "").strip()
            if t:
                return t
        except Exception:
            pass

        # 3) attribute fallbacks
        try:
            for attr in ("aria-label", "title"):
                val = (a.get_attribute(attr) or "").strip()
                if val:
                    return val
        except Exception:
            pass

        return ""


    def _visible_game_links(self, scope: Locator | Page) -> List[Locator]:
        """
        Scan the given scope and return unique, visible <a> elements that look like game links.
        A link qualifies if it's visible and its href suggests a game page.
        """
        seen: set[str] = set()
        out: List[Locator] = []
        for loc in self._candidate_card_locators(scope):
            try:
                n = loc.count()
            except Exception:
                continue
            for i in range(n):
                li = loc.nth(i)
                try:
                    if not li.is_visible():
                        continue
                    href = (li.get_attribute("href") or "").strip()
                    if not href:
                        continue
                    if "/games/" not in href and "/free-online-games/" not in href:
                        continue
                    if href in seen:
                        continue
                    seen.add(href)
                    out.append(li)
                except Exception:
                    continue
        return out

    def collect_all_titles(
        self,
        max_rounds: int = 15,
        try_click_more: bool = True,
        idle_after_ms: int = 300
    ) -> List[str]:
        """
        Collect titles across the entire 'Best' page by scrolling and clicking 'More' buttons.

        Args:
            max_rounds: Max scroll/click cycles to attempt (prevents runaway loops).
            try_click_more: Try 'Show more' / 'Load more' buttons when present.
            idle_after_ms: Small settle period after interactions to let the UI render.

        Returns:
            A list of normalized game titles (duplicates removed by href).
        """
        expect(self.page).to_have_url(re.compile(r"/free-online-games/best/?", re.I), timeout=8000)
        self.log.debug("[BEST] Starting full-page collection: max_rounds=%s, try_more=%s", max_rounds, try_click_more)
        
        main = self.page.locator("main")
        if main.count() == 0:
            main = self.page.locator("html")

        try:
            first_candidate = (
                main.locator("[data-testid='game-card'] a")
                .or_(main.locator("a:has(.ark-ui-game-card)"))
                .or_(main.locator(".ark-ui-game-card a"))
                .or_(main.locator("a[href*='/games/']"))
                .or_(main.locator("a[href*='/free-online-games/']"))
            ).first
            expect(first_candidate).to_be_visible(timeout=6000)
        except Exception:
            pass

        titles: dict[str, str] = {}

        def snapshot() -> None:
            for link in self._visible_game_links(main):
                try:
                    href = (link.get_attribute("href") or "").strip()
                    if not href:
                        continue
                    text = self._text_from_link(link)
                    text = " ".join(text.split())
                    if text:
                        titles[href] = text
                except Exception:
                    continue

        def click_more_if_any() -> bool:
            if not try_click_more:
                return False
            patterns = [
                re.compile(r"\bshow\s+more\b", re.I),
                re.compile(r"\bload\s+more\b", re.I),
                re.compile(r"^more$", re.I),
            ]
            for pat in patterns:
                btn = (
                    main.get_by_role("button", name=pat)
                    .or_(main.get_by_role("link", name=pat))
                    .or_(main.get_by_text(pat))
                ).first
                try:
                    if btn and btn.is_visible():
                        self.log.debug("[BEST] Clicking 'more' button matching: %s", pat.pattern)
                        btn.click()
                        if idle_after_ms:
                            self.page.wait_for_timeout(idle_after_ms)
                        return True
                except Exception:
                    continue
            return False

        snapshot()

        for _ in range(max_rounds):
            sc_before = len(titles)
            clicked = click_more_if_any()
            self.page.mouse.wheel(0, 1400)
            if idle_after_ms:
                self.page.wait_for_timeout(idle_after_ms)
            snapshot()
            sc_after = len(titles)
            # Stop when no 'more' was clicked and the snapshot size didn't grow.
            if not clicked and sc_after <= sc_before:
                break
            
        # Evidence for the test report (useful when content volume changes over time)
        self.log.info("[BEST] Total titles collected in 'Best' section: %s", len(titles))
        return list(titles.values())

    def collect_primary_grid_titles(self, idle_after_ms: int = 250) -> list[str]:
        """
        Collect titles **only** from the primary 'Best' grid.

        Strategy:
        A) If a visible "Show/Load more" is present, climb to its container
            and click until it disappears, then harvest titles from that scope.
        B) Otherwise, choose the <section>/<div> inside <main> with the largest
            concentration of game links (ignores 'Recommended/Trending' clusters).

        Returns:
            A list of normalized titles from the main grid (unique by href).
        """
        expect(self.page).to_have_url(re.compile(r"/free-online-games/best/?", re.I), timeout=8000)
        main = self.page.locator("main")
        if main.count() == 0:
            main = self.page.locator("html")

        pat_more = [
            re.compile(r"\bshow\s+more\b", re.I),
            re.compile(r"\bload\s+more\b", re.I),
            re.compile(r"^more$", re.I),
        ]
        more_btn = None
        for pat in pat_more:
            cand = (
                main.get_by_role("button", name=pat)
                .or_(main.get_by_role("link", name=pat))
                .or_(main.get_by_text(pat))
            ).first
            try:
                if cand and cand.is_visible():
                    more_btn = cand
                    break
            except Exception:
                continue

        grid_scope = None
        if more_btn:
            for ancestor_tag in ("section", "div", "main"):
                anc = more_btn.locator(f"xpath=ancestor::{ancestor_tag}[1]")
                try:
                    if anc.count() > 0:
                        has_cards = (
                            anc.locator("[data-testid='game-card'] a")
                            .or_(anc.locator(".ark-ui-game-card a"))
                            .or_(anc.locator("a[href*='/games/']"))
                        )
                        if has_cards.count() > 0:
                            grid_scope = anc
                            break
                except Exception:
                    continue

            if grid_scope:
                def _click_more_if_any() -> bool:
                    for pat in pat_more:
                        btn = (
                            grid_scope.get_by_role("button", name=pat)
                            .or_(grid_scope.get_by_role("link", name=pat))
                            .or_(grid_scope.get_by_text(pat))
                        ).first
                        try:
                            if btn and btn.is_visible():
                                btn.click()
                                if idle_after_ms:
                                    self.page.wait_for_timeout(idle_after_ms)
                                return True
                        except Exception:
                            continue
                    return False

                for _ in range(10):
                    if not _click_more_if_any():
                        break

        if grid_scope is None:
            ignore_headings = re.compile(r"(recommended|you may also like|popular|trending)", re.I)
            candidates = main.locator("section, div:has(a[href*='/games/'])")
            best_loc = None
            best_count = 0
            total = candidates.count()
            for i in range(min(total, 60)):
                sec = candidates.nth(i)
                try:
                    if not sec.is_visible():
                        continue
                    heading = (
                        sec.get_by_role("heading")
                        .or_(sec.locator("h1, h2, h3, h4, h5, h6"))
                    ).first
                    if heading.count() > 0:
                        txt = (heading.inner_text() or "").strip()
                        if ignore_headings.search(txt):
                            continue
                    links = (
                        sec.locator("[data-testid='game-card'] a")
                        .or_(sec.locator(".ark-ui-game-card a"))
                        .or_(sec.locator("a[href*='/games/']"))
                    )
                    cnt = links.count()
                    if cnt > best_count:
                        best_count = cnt
                        best_loc = sec
                except Exception:
                    continue
            grid_scope = best_loc or main

        seen = set()
        titles: list[str] = []
        selectors = [
            "[data-testid='game-card'] a",
            ".ark-ui-game-card a",
            "a[href*='/games/']",
        ]
        for sel in selectors:
            loc = grid_scope.locator(sel)
            try:
                n = loc.count()
            except Exception:
                continue
            for i in range(n):
                a = loc.nth(i)
                try:
                    if not a.is_visible():
                        continue
                    href = (a.get_attribute("href") or "").strip()
                    if not href or "/games/" not in href:
                        continue
                    if href in seen:
                        continue
                    text = ""
                    try:
                        tnode = a.locator("[data-testid*='title' i]").first
                        if tnode.count() > 0:
                            text = (tnode.inner_text() or "").strip()
                    except Exception:
                        pass
                    if not text:
                        text = (a.inner_text() or "").strip()
                    text = " ".join(text.split())
                    if text:
                        seen.add(href)
                        titles.append(text)
                except Exception:
                    continue
        # Evidence: number of titles found in the primary grid
        self.log.info("[BEST] Primary grid titles: %s", len(titles))
        return titles
