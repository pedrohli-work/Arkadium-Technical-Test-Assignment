"""
'Best Games' section validation (Arkadium automated-testing requirement iii).

Goal:
    After accessing the 'Best' section, ensure a non-trivial list of games is present.

Steps:
  1) Navigate to BASE_URL.
  2) From the header, go to the 'Best' section.
  3) Collect titles from the primary grid via BestPage.collect_primary_grid_titles().
  4) Assert a reasonable count (10–40 items).
  5) Save a JSON artifact with count and titles (sorted for stable diffs).
  6) (Optional) Save a screenshot as visual evidence.

Notes:
  - We purposefully assert ranges, because public site content can vary.
  - If Arkadium provides an authoritative list, this test can be complemented
    by a subset assertion in a separate test file without changing this one.
"""

from __future__ import annotations

import json
import os
import re
import pytest
from playwright.sync_api import expect

from pages.base_page import BasePage
from pages.header import Header
from pages.best_page import BestPage

pytestmark = [pytest.mark.best]

@pytest.mark.smoke
def test_best_section_lists_games(page, env) -> None:
    base = BasePage(page)

    # 1) Navigate to homepage
    base.goto(env["BASE_URL"] + "/", idle_after_ms=600)

    # 2) User flow: open 'Best' via header (preferred over direct URL)
    header = Header(page)
    header.go_to_best_section()
    expect(page).to_have_url(re.compile(r"/free-online-games/best/?", re.I), timeout=8000)

    # 3) Collect ONLY the primary grid and build evidence
    best = BestPage(page)
    titles = best.collect_primary_grid_titles(idle_after_ms=250)

    # 4) Minimal sanity
    assert titles, "Nenhum jogo encontrado na página Best."
    # The official listing typically ranges around 20–30 items; use a safe window
    assert 10 <= len(titles) <= 40, f"Contagem inesperada ({len(titles)}) para a Best."

    # 5) Persist evidence
    # Sort for stable diffs across runs/OSes (does not affect the assertion logic)
    titles_sorted = sorted(titles, key=str.casefold)
    os.makedirs("artifacts", exist_ok=True)

    out_path = "artifacts/best_games.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump({"count": len(titles_sorted), "items": titles_sorted}, f, ensure_ascii=False, indent=2)
    base.log.info("[ARTIFACT] Saved JSON: %s (count=%s)", out_path, len(titles_sorted))

    # Optional: visual evidence (non-blocking in headless/CI edge cases)
    try:
        page.screenshot(path="artifacts/best_section.png", full_page=True)
        base.log.info("[ARTIFACT] Saved screenshot: artifacts/best_section.png")
    except Exception:
        pass

