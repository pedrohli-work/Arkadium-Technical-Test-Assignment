"""
E2E validation for Arkadium requirement (i):
Ensure the Support icon in the header opens a modal/panel that contains:
    "Chat with us", "FAQs", "Contact support", "WhatsApp".

Flow:
  1) Navigate to BASE_URL.
  2) Open the Support panel via Header.open_support_modal().
  3) Assert the four sections with SupportModal.expect_sections().
  4) Save visual evidence (screenshot). Optionally, highlight sections in video.

Notes:
  - This test targets a public site; UI text/structure can vary slightly.
  - We assert presence first, then collect evidence in a best-effort manner.
"""

from __future__ import annotations

import os
import time
import json
import pytest

from pages.base_page import BasePage
from pages.header import Header
from pages.support_modal import SupportModal

pytestmark = [pytest.mark.support, pytest.mark.smoke]


def test_support_modal_has_all_sections(page, env) -> None:
    """
    Given the Support button in the header (question mark icon),
    when it is clicked,
    then the modal/panel must show: "Chat with us", "FAQs", "Contact support", "WhatsApp".
    """
    base = BasePage(page)
    base.goto(env["BASE_URL"] + "/")

    # Open the Support modal via the Header page-object
    header = Header(page)
    dialog_scope = header.open_support_modal()

    # tests/test_support_modal.py (trecho final do teste)
    modal = SupportModal(dialog_scope)
    modal.expect_sections(timeout=8000)  # assert first

    # ---- JSON evidence: required sections (and the visible text if available) ----
    try:
        os.makedirs("artifacts", exist_ok=True)
        run_tag = os.getenv("RUN_TAG") or time.strftime("%Y%m%d-%H%M%S")
        # try to read visible titles from data-testids; fallback to canonical labels
        required_testids = [
            "support-chat-with-us-title",
            "support-faqs-title",
            "support-contact-support-title",
            "support-whatsapp-title",
        ]
        observed = []
        for tid in required_testids:
            try:
                loc = page.get_by_test_id(tid)
                if loc.count() > 0:
                    txt = (loc.first.inner_text() or "").strip()
                    if txt:
                        observed.append({"testid": tid, "text": txt})
                    else:
                        observed.append({"testid": tid, "text": None})
            except Exception:
                observed.append({"testid": tid, "text": None})

        payload = {
            "test": "test_support_modal_has_all_sections",
            "url": page.url,
            "required_sections": ["Chat with us", "FAQs", "Contact support", "WhatsApp"],
            "observed": observed,
            "timestamp": run_tag,
        }
        json_path = f"artifacts/support_modal_sections_{run_tag}.json"
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)
        base.log.info("[ARTIFACT] Saved JSON: %s", json_path)
    except Exception:
        pass

    # ---- PNG evidence (unique filename; best-effort) ----
    try:
        # last safety: hide any privacy overlay
        try:
            header._dismiss_cookies_if_present()
        except Exception:
            pass
        out_path = f"artifacts/support_modal_evidence_{run_tag}.png"
        page.screenshot(path=out_path, full_page=True)
        base.log.info("[ARTIFACT] Saved screenshot: %s", out_path)
    except Exception:
        pass
