"""
SupportModal: assertion and evidence utilities for the Support modal/panel.

Validates that four required sections are present:
    'Chat with us', 'FAQs', 'Contact support', 'WhatsApp'.

Provides:
- expect_sections(): visible-text first, then data-testid fallback.
- verify_and_show_sections(): highlights sections in video evidence.
- Automatic cleanup of privacy overlays (Quantcast).
- Works with either the modal Locator or full Page context.

Design notes:
- Prefer role/name/text queries; use data-testid as a controlled fallback.
- Never let consent overlays block validation; cleanup is best-effort.
- Public site UIs change: keep logs at INFO/DEBUG for triage.
"""

from __future__ import annotations

from typing import Iterable, Union

from playwright.sync_api import Page, Locator, expect
from utils.logger import get_logger


Scope = Union[Page, Locator]


class SupportModal:
    """
    Encapsulates assertions and visible evidence for the Support modal/panel content.

    Responsibilities:
      - Confirm presence of the four required sections via visible text.
      - If text matches are blocked (overlay/wrong scope), fall back to data-testids.
      - Provide video-friendly evidence: highlight, hover, optional safe click.
    """

    def __init__(self, scope: Scope) -> None:
        """
        Args:
            scope: A Playwright Page or a Locator representing the modal/dialog container.
                   Pass the locator returned by Header.open_support_modal(). If that method
                   fell back to the whole page, passing Page works as well.
        """
        self.scope = scope
        self.log = get_logger("ui.pages.support_modal")

    # -------------- helpers --------------

    def _nuke_privacy_if_any(self) -> None:
        """
        Remove the Quantcast privacy overlay if it's visible (last-resort cleanup).

        Note:
            This is intentionally best-effort and must never raise; tests should continue
            even if the overlay cannot be removed programmatically.
        """
        try:
            scope_page = self.scope if isinstance(self.scope, Page) else self.scope.page
            if not scope_page:
                return
            qc = scope_page.locator("#qc-cmp2-container")
            if qc.count() > 0 and qc.first.is_visible():
                self.log.debug("Quantcast overlay detected; attempting removal for test flow.")
                scope_page.evaluate("el => el.remove()", qc.first)
                scope_page.wait_for_timeout(50)
        except Exception:
            # never block the test because of cleanup
            self.log.debug("Overlay cleanup failed (continuing).")
            pass

    # -------------- public API --------------

    def expect_sections(self, timeout: int = 10000) -> None:
        """
        Assert that all required sections/texts are present.

        Strategy:
        1) Prefer visible text matches (role=link/button, then generic text),
        2) If blocked by overlays or wrong scoping, fall back to data-testids,
            searching in the dialog, the page, and any visible iframes.
        """
        # ensure overlay isn't blocking us
        self._nuke_privacy_if_any()

        # 1) try visible text/link/button within current scope (+auto-wait)
        try:
            buckets = [
                [r"(?i)\bchat with us\b", r"(?i)\blive chat\b", r"(?i)\bchat\b"],
                [r"(?i)\bfaq(?:s)?\b", r"(?i)\bhelp\s*center\b", r"(?i)\bhelp\s*centre\b"],
                [r"(?i)\bcontact support\b", r"(?i)\bcontact us\b", r"(?i)\bemail us\b", r"(?i)\bsupport\b"],
                [r"(?i)\bwhats\s*app\b", r"(?i)\bwhatsapp\b"],
            ]
            self.log.debug("Checking Support sections by visible text.")
            for variants in buckets:
                self._expect_any_visible_text(variants, timeout=timeout)
            return
        except Exception:
            self.log.debug(
                "Falling back to testid-based 'attached' assertions (dialog scope might be wrong or overlay visible)."
            )

        # clean again before fallback, just in case a new overlay appeared
        self._nuke_privacy_if_any()

        # 2) fallback by data-testid: search within dialog, page and visible iframes
        testids = [
            "support-chat-with-us-title",
            "support-faqs-title",
            "support-contact-support-title",
            "support-whatsapp-title",
        ]

        def _page_of(scope: Scope) -> Page | None:
            if isinstance(scope, Page):
                return scope
            try:
                return scope.page  # type: ignore[attr-defined]
            except Exception:
                return None

        scopes: list[Locator] = []
        if isinstance(self.scope, Page):
            scopes.append(self.scope.locator("html"))
            page = self.scope
        else:
            scopes.append(self.scope)
            page = _page_of(self.scope)
            if page:
                scopes.append(page.locator("html"))

        if page:
            iframes = page.locator("iframe")
            self.log.debug("Scanning %s visible iframe(s) for Support testids.", iframes.count())
            for i in range(iframes.count()):
                try:
                    if not iframes.nth(i).is_visible():
                        continue
                    frame = page.frame_locator(f"iframe:nth-of-type({i+1})")
                    scopes.append(frame.locator(":root"))
                except Exception:
                    continue

        for tid in testids:
            attached = False
            last_exc: Exception | None = None
            for scope in scopes:
                try:
                    el = scope.get_by_test_id(tid)
                    expect(el).to_be_attached(timeout=timeout)
                    self.log.info('Support section found (testid): %s', tid)
                    attached = True
                    break
                except Exception as exc:
                    last_exc = exc
                    continue
            if not attached:
                assert last_exc is not None
                raise last_exc

    # -------------- internals --------------

    def _expect_any_visible_text(self, patterns: Iterable[str], timeout: int) -> None:
        """
        Pass if ANY of the given regex patterns is visible within the scope, otherwise fail.
        Tries common roles (link/button) before falling back to generic text.
        """
        last_err: Exception | None = None
        for pattern in patterns:
            try:
                candidate = (
                    self._s().get_by_role("link", name=pattern)
                    .or_(self._s().get_by_role("button", name=pattern))
                    .or_(self._s().get_by_text(pattern, exact=False))
                )
                self.log.debug("SupportModal looking for pattern: %s", pattern)
                expect(candidate).to_be_visible(timeout=timeout)
                self.log.info('Support section found (text): %s', pattern)
                return
            except Exception as exc:  # try next variant
                last_err = exc
        self.log.debug("None of the patterns became visible; raising last error.")
        assert last_err is not None
        raise last_err

    def _s(self) -> Locator:
        """Normalize the scope to a Locator for uniform querying."""
        if isinstance(self.scope, Page):
            return self.scope.locator("html")
        return self.scope

    def verify_and_show_sections(self, timeout: int = 8000, highlight_ms: int = 600) -> None:
        """
        Produce explicit, visible evidence in the video for each required section:
        - Resolve each section element (by visible text or data-testid),
        - Scroll into view, visually highlight it, hover it,
        - Try a safe click if it looks like a tab/same-panel action (no navigation).

        Notes:
            This method is for evidence; it does not assert. Use `expect_sections()`
            first to ensure presence, then call this to make the video self-explanatory.
        """
        # ensure overlay isn't blocking us during evidence steps
        self._nuke_privacy_if_any()
        self.log.debug("Starting 'verify_and_show_sections' evidence routine.")
        from typing import List, Tuple

        LabelSpec = Tuple[str, list[str], str]  # (label, text patterns, testid)
        specs: List[LabelSpec] = [
            ("Chat with us",
             [r"(?i)\bchat with us\b", r"(?i)\blive chat\b", r"(?i)\bchat\b"],
             "support-chat-with-us-title"),
            ("FAQs",
             [r"(?i)\bfaq(?:s)?\b", r"(?i)\bhelp\s*center\b", r"(?i)\bhelp\s*centre\b"],
             "support-faqs-title"),
            ("Contact support",
             [r"(?i)\bcontact support\b", r"(?i)\bcontact us\b", r"(?i)\bemail us\b", r"(?i)\bsupport\b"],
             "support-contact-support-title"),
            ("WhatsApp",
             [r"(?i)\bwhats\s*app\b", r"(?i)\bwhatsapp\b"],
             "support-whatsapp-title"),
        ]

        def _page_of(scope: Scope):
            if isinstance(scope, Page):
                return scope
            try:
                return scope.page  # type: ignore[attr-defined]
            except Exception:
                return None

        scopes: list[Locator] = []
        if isinstance(self.scope, Page):
            scopes.append(self.scope.locator("html"))
            page = self.scope
        else:
            scopes.append(self.scope)
            page = _page_of(self.scope)
            if page:
                scopes.append(page.locator("html"))

        if page:
            ifr = page.locator("iframe")
            for i in range(ifr.count()):
                try:
                    if not ifr.nth(i).is_visible():
                        continue
                    frame = page.frame_locator(f"iframe:nth-of-type({i+1})")
                    scopes.append(frame.locator(":root"))
                except Exception:
                    continue

        def _highlight(loc: Locator) -> None:
            try:
                loc.scroll_into_view_if_needed()
            except Exception:
                pass
            try:
                # add a visible outline for the recording
                loc.evaluate("el => { el.dataset._oldOutline = el.style.outline; el.style.outline = '3px solid magenta'; }")
            except Exception:
                pass
            try:
                loc.hover()
            except Exception:
                pass
            try:
                # small pause so the highlight is visible in the video
                (page or self.scope).wait_for_timeout(highlight_ms)  # type: ignore[arg-type]
            except Exception:
                pass
            try:
                # restore outline (best effort)
                loc.evaluate("el => { if (el.dataset._oldOutline !== undefined) el.style.outline = el.dataset._oldOutline; }")
            except Exception:
                pass

        for human_label, patterns, testid in specs:
            element: Locator | None = None
            # 1) resolve by text (visible preferred)
            for pat in patterns:
                for scope in scopes:
                    cand = (
                        scope.get_by_role("link", name=pat)
                        .or_(scope.get_by_role("button", name=pat))
                        .or_(scope.get_by_text(pat, exact=False))
                    )
                    try:
                        expect(cand).to_be_attached(timeout=timeout)
                        element = cand
                        self.log.info('Resolved section "%s" via text pattern: %s', human_label, pat)
                        break
                    except Exception:
                        continue
                if element:
                    break

            # 2) fallback by testid
            if not element:
                for scope in scopes:
                    cand = scope.get_by_test_id(testid)
                    try:
                        expect(cand).to_be_attached(timeout=timeout)
                        element = cand
                        self.log.info('Resolved section "%s" via data-testid: %s', human_label, testid)
                        break
                    except Exception:
                        continue

            assert element is not None, f'Could not resolve section element for "{human_label}"'

            # 4) highlight + hover (visible in the video)
            _highlight(element)
            self.log.info('Highlighted and hovered: "%s"', human_label)

            # 5) try a safe click (avoid external navigation)
            try:
                href = element.get_attribute("href")
                if href and not href.startswith("#"):
                    self.log.info('Skipped click on "%s" (href navigation likely).', human_label)
                else:
                    element.click(no_wait_after=True, trial=False)
                    (page or self.scope).wait_for_timeout(150)  # type: ignore[arg-type]
                    self.log.info('Clicked (safe) on "%s".', human_label)
            except Exception:
                self.log.info('Click not performed for "%s" (kept as visual evidence only).', human_label)
