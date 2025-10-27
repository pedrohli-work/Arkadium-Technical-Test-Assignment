"""
Header: interactions with the global Arkadium top bar.

This module prefers role/name/text locators and uses conservative fallbacks,
because the public site can change. Cookie banner handling is best-effort and
must never block the test flow.

Features:
- Cookie-banner dismissal (Quantcast + generic consent).
- Opening Support modal, Search dialog, and navigation to 'Best' section.
- Adaptive handling for desktop/mobile (hamburger menu detection).
- Fallback strategies for missing triggers (force click or direct URL).

Core helper for automated scenarios:
    (i) Support modal sections
    (ii) Search dialog category
    (iii) Best section navigation
"""

from __future__ import annotations
import re
from playwright.sync_api import Page, Locator, expect

from utils.logger import get_logger


class Header:
    """
    Encapsulates header actions:
    - Dismiss cookie banner (if present)
    - Open Support modal (question-mark icon / 'Support icon' image)
    - Open Search and return the search input
    - Navigate to 'Best' section

    Design notes:
      - Never hard-fail on cookie consent; prioritize continuing the user flow.
      - Favor accessible roles/names for stability; use CSS only as fallback.
      - Use minimal sleeps (wait_for_timeout) as visual stabilizers, not as logic.
    """

    def __init__(self, page: Page) -> None:
        self.page = page
        self.log = get_logger("ui.pages.header")

    # ----------------- cookie / overlays -----------------

    def _dismiss_cookies_if_present(self) -> None:
        """
        Dismiss GDPR/consent overlays before interacting with header.
        Handles Quantcast CMP v2 (#qc-cmp2-container) and generic privacy dialogs.
        IMPORTANT: clicks **buttons only** (never links) to avoid navigating to Privacy Policy.
        As a last resort, removes the overlay so it stops intercepting clicks.
        """
        try:
            # Early exit note:
            #   If nothing matches below, this helper must never raise — tests should proceed.

            # -------------------- Quantcast CMP v2 --------------------
            qc = self.page.locator("#qc-cmp2-container")
            if qc.count() > 0 and qc.first.is_visible():
                accept_patterns = [
                    r"(?i)\baccept all\b",
                    r"(?i)\bi accept\b",
                    r"(?i)\bi agree\b",
                    r"(?i)\bagree\b",
                    r"(?i)\ballow all\b",
                    r"(?i)\bok\b",
                    r"(?i)\bcontinue\b",
                ]
                candidates = [
                    *(qc.get_by_role("button", name=p) for p in accept_patterns),
                    qc.locator("button:has-text('I Accept')"),
                    qc.locator("button:has-text('I Agree')"),
                    qc.locator("button:has-text('AGREE')"),
                    qc.locator("button[mode='primary']"),
                    qc.locator(".qc-cmp2-summary-buttons button"),
                    qc.locator(".qc-cmp2-footer button"),
                ]
                for btn in candidates:
                    try:
                        if btn.count() > 0 and btn.first.is_visible():
                            # Hard guard: DO NOT click anchors (or buttons nested in anchors)
                            is_anchor = False
                            try:
                                is_anchor = bool(btn.first.evaluate(
                                    "el => ((el.tagName && el.tagName.toLowerCase() === 'a') || (el.closest && el.closest('a')))"
                                ))
                            except Exception:
                                pass
                            if is_anchor:
                                continue

                            # Safer click: trigger via JS para evitar navegação acidental
                            try:
                                btn.first.evaluate("el => { el.click(); }")
                            except Exception:
                                btn.first.click()

                            self.page.wait_for_timeout(150)
                            if qc.first.is_hidden():
                                self.log.debug("Cookie banner (Quantcast) dismissed via button.")
                                return
                    except Exception:
                        continue

                # last resort: hide/remove overlay (no navigation)
                try:
                    self.page.evaluate("el => el.remove()", qc.first)
                    self.page.wait_for_timeout(50)
                    self.log.debug("Cookie banner (Quantcast) removed as last resort.")
                    return
                except Exception:
                    pass

            # -------------------- Generic privacy dialogs/regions --------------------
            # Only attempt if Quantcast wasn't present or still visible.
            containers = [
                    self.page.get_by_role("dialog"),
                    self.page.get_by_role("region"),
            ]
            accept_patterns = [
                r"(?i)\baccept all\b",
                r"(?i)\bi accept\b",
                r"(?i)\baccept\b",
                r"(?i)\bi agree\b",
                r"(?i)\bagree\b",
                r"(?i)\bok\b",
                r"(?i)\bcontinue\b",
            ]
            privacy_re = re.compile(r"(?i)privacy|we value your privacy|cookies|consent")

            for cont in containers:
                cnt = cont.filter(has_text=privacy_re)
                if cnt.count() == 0:
                    continue
                scope = cnt.nth(0)
                if not scope.is_visible():
                    continue

                # BUTTONS ONLY (no links / no generic text)
                for pat in accept_patterns:
                    try:
                        btn = scope.get_by_role("button", name=pat)
                        if btn.count() > 0 and btn.first.is_visible():
                            is_anchor = False
                            try:
                                is_anchor = bool(btn.first.evaluate(
                                    "el => ((el.tagName && el.tagName.toLowerCase() === 'a') || (el.closest && el.closest('a')))"
                                ))
                            except Exception:
                                pass
                            if is_anchor:
                                continue

                            try:
                                btn.first.evaluate("el => { el.click(); }")
                            except Exception:
                                btn.first.click()

                            self.page.wait_for_timeout(150)
                            self.log.debug("Cookie banner dismissed via generic dialog button: %s", pat)
                            return
                    except Exception:
                        continue

            # -------------------- Global last resort --------------------
            # If still there, try any visible button with "agree/accept" on the whole page (buttons only).
            for pat in accept_patterns:
                try:
                    btn = self.page.get_by_role("button", name=pat)
                    if btn.count() > 0 and btn.first.is_visible():
                        is_anchor = False
                        try:
                            is_anchor = bool(btn.first.evaluate(
                                "el => ((el.tagName && el.tagName.toLowerCase() === 'a') || (el.closest && el.closest('a')))"
                            ))
                        except Exception:
                            pass
                        if is_anchor:
                            continue

                        try:
                            btn.first.evaluate("el => { el.click(); }")
                        except Exception:
                            btn.first.click()

                        self.page.wait_for_timeout(150)
                        self.log.debug("Cookie banner dismissed via global fallback button: %s", pat)
                        return
                except Exception:
                    continue

        except Exception:
            # Never hard-fail here
            pass

        # Final safety: hide Quantcast container if still visible (no navigation)
        try:
            if self.page.locator("#qc-cmp2-container").first.is_visible():
                self.log.debug("Privacy overlay still visible after dismiss; forcing hide via JS.")
                self.page.evaluate("""
                    () => {
                        const qc = document.querySelector('#qc-cmp2-container');
                        if (qc) {
                            qc.style.display = 'none';
                            qc.style.visibility = 'hidden';
                            qc.style.pointerEvents = 'none';
                            qc.setAttribute('aria-hidden', 'true');
                        }
                    }
                """)
                self.page.wait_for_timeout(100)
        except Exception:
            pass


    # ----------------- support -----------------

    def _find_support_trigger(self) -> Locator | None:
        """
        Try multiple strategies to locate the Support trigger:
        - <img alt="Support icon"> or role=img "Support"
        - button/link with accessible name Support/Help or containing '?'
        - fallback: image with 'help-circle.svg' in src
        """
        options: list[Locator] = [
            self.page.get_by_role("img", name=r"(?i)\bsupport\b").first,
            self.page.locator("img[alt*='Support' i]").first,  # <img alt="Support icon">
            self.page.get_by_role("button", name=r"(?i)\b(support|help)\b"),
            self.page.get_by_role("link", name=r"(?i)\b(support|help)\b"),
            self.page.locator("button:has-text('?'), a:has-text('?')"),
            self.page.locator("img[src*='help-circle.svg']").first,
        ]
        for loc in options:
            try:
                if loc.is_visible():
                    self.log.debug("[HEADER] Found support trigger via candidate selector.")
                    return loc
            except Exception:
                continue
        return None

    def open_support_modal(self) -> Locator:
        """
        Click the Support trigger and return the modal/dialog scope (or page as fallback).
        Handles cookie overlays and forces click if necessary. If it didn't open,
        fallback to querystring (?modal=support) and verify presence by testids.
        """
        self._dismiss_cookies_if_present()

        def _support_opened() -> bool:
            # Consider opened if any known support testid is attached somewhere in the page
            tids = [
                "support-chat-with-us-title",
                "support-faqs-title",
                "support-contact-support-title",
                "support-whatsapp-title",
            ]
            for tid in tids:
                if self.page.get_by_test_id(tid).count() > 0:
                    return True
            return False

        # 1) try to locate and click the icon
        trigger = self._find_support_trigger()
        if trigger is not None:
            ancestor = trigger.locator("xpath=ancestor::*[self::button or self::a][1]")
            try:
                if ancestor.count() > 0 and ancestor.nth(0).is_visible():
                    ancestor.nth(0).click(timeout=5000)
                else:
                    trigger.click(timeout=5000)
            except Exception:
                try:
                    (ancestor.nth(0) if ancestor.count() > 0 else trigger).click(force=True, timeout=5000)
                except Exception:
                    pass

            self._dismiss_cookies_if_present()
            self.page.wait_for_timeout(200)

        # 2) if not opened, direct fallback by URL
        if not _support_opened():
            self.log.debug("[HEADER] Support dialog not detected; navigating with ?modal=support fallback.")
            base = self.page.url.split("?")[0]
            self.page.goto(base + "?modal=support")
            self.page.wait_for_timeout(200)

        # 3) prefer dialog; otherwise return full page scope
        dialog = self.page.get_by_role("dialog")
        if dialog.count() > 0:
            self.log.debug("[HEADER] Support dialog detected via role=dialog.")
            expect(dialog.nth(0)).to_be_visible()
            return dialog.nth(0)

        return self.page.locator("html")

    # ----------------- search -----------------

    def open_search(self) -> Locator:
        """
        Open the search component and return the search input locator.
        Use robust selectors and proper regex flags (re.I) instead of inline (?i).

        Note:
            Some layouts keep the search input always visible. Clicking a 'Search'
            button is best-effort and ignored if missing.
        """
        # Ensure no overlay blocks header interactions
        try:
            self._dismiss_cookies_if_present()
        except Exception:
            pass

        try:
            trigger = self.page.get_by_role("button", name=re.compile(r"\b(search|buscar|find)\b", re.I))
            if trigger and trigger.is_visible():
                trigger.click(timeout=5000)
        except Exception:
            pass

        search_input = (
            self.page.get_by_placeholder(re.compile(r"search", re.I))
            .or_(self.page.get_by_role("textbox", name=re.compile(r"(search|buscar|find)", re.I)))
            .or_(self.page.locator("input[type='search'], input[placeholder*='search' i]"))
        ).first

        expect(search_input).to_be_visible()
        return search_input

    # ----------------- best -----------------

    def go_to_best_section(self) -> None:
        """
        Navigate to the 'Best' section.

        Preference order:
        1) top pill/link with data-testid="pill" and href '/free-online-games/best/',
        2) topbar link (role=link 'Best' or data-testid='topbar-link'),
        3) direct URL navigation as fallback.

        Note:
            This method intentionally tolerates missing/hidden triggers and falls back
            to safe navigation. Never raise just because a specific trigger changed.
        """
        self._dismiss_cookies_if_present()

        pill = self.page.locator("a[data-testid='pill'][href='/free-online-games/best/']").first
        try:
            if pill.count() > 0 and pill.is_visible():
                with self.page.expect_navigation(timeout=8000):
                    pill.click()
                return
        except Exception:
            pass

        best = (
            self.page.get_by_role("link", name=re.compile(r"^best$", re.I))
            .or_(self.page.locator("[data-testid='topbar-link'][href$='/free-online-games/best/']"))
        ).first
        try:
            if best.count() > 0 and best.is_visible():
                with self.page.expect_navigation(timeout=8000):
                    best.click()
                return
        except Exception:
            pass

        try:
            origin = self.page.evaluate("() => location.origin")
        except Exception:
            origin = "https://www.arkadium.com"
        self.page.goto(f"{origin}/free-online-games/best/", wait_until="domcontentloaded")


    def _is_hamburger_visible(self) -> bool:
        """
        Heuristically detect the presence of a mobile hamburger trigger.
        Uses role/name hints and presence of an <svg> icon to reduce false-positives.
        """
        candidates = [
            self.page.get_by_role("button", name=re.compile(r"(menu|open menu|hamburger)", re.I)),
            self.page.locator("[data-testid*='menu' i], [aria-label*='menu' i]"),
            self.page.locator("button:has(svg)"),
        ]
        for c in candidates:
            try:
                if c.count() > 0 and c.first.is_visible():
                    btn = c.first
                    svg_ok = False
                    try:
                        svg_ok = btn.locator("svg").count() > 0
                    except Exception:
                        pass
                    return True if svg_ok or "menu" in (btn.get_attribute("aria-label") or "").lower() else False
            except Exception:
                continue
        return False


    def _open_hamburger_menu(self) -> bool:
        """
        Attempt to open the hamburger menu. Returns True if a navigation container
        becomes visible (role=navigation or nav/aside).
        """
        try:
            trigger = (
                self.page.get_by_role("button", name=re.compile(r"(menu|open menu|hamburger)", re.I))
                .or_(self.page.locator("[data-testid*='menu' i], [aria-label*='menu' i]"))
                .or_(self.page.locator("button:has(svg)"))
            ).first
            if trigger and trigger.is_visible():
                trigger.click()
                menu = self.page.get_by_role("navigation").first.or_(
                    self.page.locator("nav, aside, [data-testid*='menu' i]")
                ).first
                try:
                    expect(menu).to_be_visible(timeout=2000)
                    return True
                except Exception:
                    self.page.wait_for_timeout(300)
                    try:
                        expect(menu).to_be_visible(timeout=1500)
                        return True
                    except Exception:
                        return False
        except Exception:
            return False
        return False


    def _click_best_in_menu(self) -> bool:
        """
        With the hamburger menu open, click the 'Best' entry when available.
        Returns True if navigation occurs.
        """
        try:
            menu_scope = (
                self.page.get_by_role("navigation")
                .or_(self.page.locator("nav, aside, [data-testid*='menu' i]"))
            ).first
            if menu_scope and menu_scope.is_visible():
                best_link = (
                    menu_scope.get_by_role("link", name=re.compile(r"^best$", re.I))
                    .or_(menu_scope.locator("[href$='/free-online-games/best/']"))
                ).first
                if best_link and best_link.is_visible():
                    with self.page.expect_navigation():
                        best_link.click()
                    return True
        except Exception:
            return False
        return False
