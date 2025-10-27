"""
HomePage: logic to extract 'Best Games' titles from the Arkadium homepage.

Includes:
- Harvest of <a href*='/games/'> links, scrolling and “Load more”.
- Region detection via headings ('Best', 'Best Games', localized variants).
- Carousel awareness: detect 'Next' buttons, swipe/scroll multiple times.

Design notes:
- Prefer role/name/text selectors; use CSS only as a fallback.
- Treat content as volatile on a public site (be tolerant, keep logging).

Extends BasePage for uniform waits and assertions.
"""

from __future__ import annotations

from typing import Optional, Pattern, Set, Union
import re
from playwright.sync_api import Page, Locator, expect

from utils.logger import get_logger
from utils.waits import wait_for_network_idle
from pages.base_page import BasePage

NameLike = Union[str, Pattern[str]]

def _only_title(txt: str) -> str:
    """
    Strip common CTAs/slogans from a visible label and normalize whitespace.
    This makes evidence lists more stable across minor UI/copy changes.
    """
    t = txt or ""
    t = re.sub(r"\b(popular|seasonal favorite|play now)\b", "", t, flags=re.I)
    t = re.sub(r"\s{2,}", " ", t).strip(" -–·|").strip()
    return t


class HomePage(BasePage):
    """
    Interactions specific to the Home page, focused on collecting titles from the
    'Best' / 'Best Games' widget (which may be a carousel).

    Goals:
      - Provide robust scraping for evidence (titles list + counts).
      - Avoid brittle selectors; tolerate minor DOM/content changes.
      - Never hard-fail on transient read issues; prefer logging + continue.
    """

    BEST_REGION_NAME: NameLike = r"(?i)\b(best|best games|melhores)\b"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.log = get_logger("ui.pages.home_page")

    # ----------------- locators -----------------
    def collect_all_titles(self, max_rounds: int = 10, try_click_more: bool = True) -> list[str]:
        """
        Collect all visible game titles on the homepage (any link pointing to '/games/').
        Strategy:
        1) Harvest current viewport.
        2) Optionally click “Load/Show more” if present.
        3) Scroll and repeat up to `max_rounds`.

        Returns:
        A list of unique titles (best-effort normalization).
        """
        seen: dict[str, None] = {}

        def harvest():
            links = self.page.locator("a[href*='/games/']")
            n = links.count()
            for i in range(n):
                a = links.nth(i)
                try:
                    if not a.is_visible():
                        continue
                    href = (a.get_attribute("href") or "").strip()
                    if not href or "/games/" not in href:
                        continue
                    name = (a.inner_text() or "").strip()
                    name = re.sub(r"\b(play now|popular)\b", "", name, flags=re.I).strip()
                    if not name:
                        aria = (a.get_attribute("aria-label") or "").strip()
                        name = aria or name
                    if name:
                        seen[name] = None
                except Exception:
                    continue
        self.log.debug("[HOME] Starting 'collect_all_titles' (max_rounds=%s, try_click_more=%s)", max_rounds, try_click_more)
        harvest()
        for _ in range(max_rounds):
            if try_click_more:
                try:
                    more = (
                        self.page.get_by_role("button", name=re.compile(r"(?i)\b(load\s*more|show\s*more)\b"))
                        .or_(self.page.get_by_role("link", name=re.compile(r"(?i)\b(load\s*more|show\s*more)\b")))
                    ).first
                    if more and more.is_visible():
                        more.click(timeout=5000)
                        self.page.wait_for_timeout(400)
                except Exception:
                    pass

            self.page.mouse.wheel(0, 1400)
            self.page.wait_for_timeout(250)
            harvest()

        result = list(seen.keys())
        self.log.info("[BEST] Total titles collected in 'Best' section: %s", len(result))
        return result


    def _best_region(self, custom_region: Optional[NameLike] = None) -> Locator:
        """
        Locate the main container for the 'Best' widget.

        Strategy:
        1) role=region with accessible name ('Best' / 'Best Games' / localized),
        2) nearest ancestor section/div of a heading named 'Best',
        3) fallback: the full page (last resort).

        Note:
        Returning a broad scope is by design—downstream harvesters filter anchors
        to '/games/' so results remain relevant even when the widget shape changes.
        """
        name = custom_region or self.BEST_REGION_NAME

        # 1) Accessible region
        region = self.page.get_by_role("region", name=name)
        if region.count() > 0:
            r = region.nth(0)
            expect(r).to_be_visible()
            return r

        # 2) Section/div identified via heading
        heading = self.page.get_by_role("heading", name=name)
        if heading.count() > 0:
            container = heading.nth(0).locator("xpath=ancestor::*[self::section or self::div][1]")
            if container.count() > 0:
                c = container.nth(0)
                expect(c).to_be_visible()
                return c

        # 3) Fallback: entire page
        self.log.debug("[HOME] 'Best' region not found via role/heading; using page as fallback.")
        return self.page.locator("html")

    def _next_button_in(self, scope: Locator) -> Optional[Locator]:
        """
        Try to find a carousel 'next' button within the given scope.

        Returns:
        A Locator for the next-arrow/button if found and visible; otherwise None.
        """
        candidates = [
            scope.get_by_role("button", name=r"(?i)\b(next|próximo|more|ver mais)\b"),
            scope.get_by_role("button", name=r"[›»→>]"),
        ]
        for cand in candidates:
            try:
                if cand.is_visible():
                    return cand
            except Exception:
                continue
        return None

    # ----------------- data collection -----------------

    def collect_best_games_titles(self, max_swipes: int = 6, idle_after_ms: int = 250) -> list[str]:
        """
        Collect titles from the homepage 'Best' widget (carousel/grid).

        Approach:
        - Identify the first container that includes game links.
        - Harvest aria-label/img alt for stable titles (ignores CTA copy).
        - Scroll/hover several times to load more content if lazy-loaded.

        Returns:
        A list of unique, normalized titles from the widget.
        """
        titles: dict[str, None] = {}

        def harvest(scope):
            links = scope.locator("a[href*='/games/']")
            n = links.count()
            for i in range(n):
                a = links.nth(i)
                try:
                    if not a.is_visible():
                        continue
                    title = (a.get_attribute("aria-label") or "").strip()
                    if not title:
                        img = a.locator("img[alt]").first
                        if img.count() > 0 and img.is_visible():
                            title = (img.get_attribute("alt") or "").strip()
                    title = _only_title(title)
                    if title:
                        titles[title] = None
                except Exception:
                    continue

        try:
            container = self.page.locator("section, main, div").filter(
                has=self.page.locator("a[href*='/games/']")
            ).first
        except Exception:
            container = self.page.locator("body")
        self.log.debug("[HOME] Starting 'collect_best_games_titles' (max_swipes=%s, idle_after_ms=%s)", max_swipes, idle_after_ms)
        harvest(container)
        for _ in range(max_swipes):
            try:
                container.hover()
            except Exception:
                pass
            self.page.mouse.wheel(0, 1000)
            if idle_after_ms:
                self.page.wait_for_timeout(idle_after_ms)
            harvest(container)

        result = list(titles.keys())
        self.log.info("[HOME] Total titles collected from 'Best' widget: %s", len(result))
        return result

    def _grab_titles_in_scope(self, scope: Locator) -> Set[str]:
        """
        Scan typical card/link elements within the scope and extract possible titles:
        - visible inner_text
        - semantic attributes: aria-label / title / data-game-title

        Returns:
        A set of normalized titles (very short strings are filtered out).
        """
        found: Set[str] = set()

        # Common card patterns: anchors, article cards, or any link role
        cards = scope.locator("a, article, [role='link']")
        count = cards.count()

        for i in range(count):
            el = cards.nth(i)

            # 1) visible text
            try:
                txt = el.inner_text().strip()
                norm = self._normalize_title(txt)
                if norm:
                    found.add(norm)
            except Exception:
                pass

            # 2) attributes
            for attr in ("aria-label", "title", "data-game-title"):
                try:
                    val = el.get_attribute(attr) or ""
                    norm = self._normalize_title(val)
                    if norm:
                        found.add(norm)
                except Exception:
                    continue

        filtered = {t for t in found if len(t) >= 3}
        if filtered:
            self.log.debug("[HOME] Collected %s titles in this sweep.", len(filtered))
        return filtered

    @staticmethod
    def _normalize_title(raw: str) -> str:
        """
        Normalize a potential title by collapsing spaces and trimming common bullets/arrows.
        This keeps equality checks stable when comparing across runs/devices.
        """
        if not raw:
            return ""
        t = " ".join(raw.split())
        t = t.strip("•·-–—:|›»←→")
        return t
