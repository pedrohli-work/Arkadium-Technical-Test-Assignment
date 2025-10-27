import os
import json
import html
from glob import glob
from datetime import datetime

ARTIFACTS_DIR = "artifacts"
REPORT_HTML = os.path.join(ARTIFACTS_DIR, "test_report_summary.html")

def h(s: str) -> str:
    """HTML-escape helper."""
    return html.escape(str(s)) if s is not None else ""

def load_latest(pattern: str):
    """Find and load the most recent JSON matching pattern."""
    files = sorted(glob(os.path.join(ARTIFACTS_DIR, pattern)), reverse=True)
    if not files:
        return None, {}
    latest = files[0]
    with open(latest, "r", encoding="utf-8") as f:
        return os.path.basename(latest), json.load(f)

def pill(text: str, kind: str = "ok") -> str:
    colors = {
        "ok":    "#18a558",
        "warn":  "#f5a524",
        "fail":  "#d93025",
        "info":  "#2563eb",
    }
    return f'<span style="display:inline-block;padding:.2rem .5rem;border-radius:999px;background:{colors.get(kind,"#2563eb")};color:#fff;font:600 12px/1.2 ui-sans-serif,system-ui"> {h(text)} </span>'

def section_header(title: str, desc: str) -> str:
    return f"""
    <section style="margin:24px 0;padding-bottom:16px;border-bottom:1px solid #e5e7eb">
      <h2 style="margin:0 0 8px 0;font:700 20px/1.3 ui-sans-serif,system-ui;color:#111827">{h(title)}</h2>
      <p style="margin:0 0 12px 0;font:400 14px/1.6 ui-sans-serif,system-ui;color:#374151">{desc}</p>
    """

def key_val_row(label: str, value: str) -> str:
    return f"""
      <div style="display:flex;gap:8px;margin:6px 0">
        <div style="width:180px;color:#6b7280;font:600 13px/1 ui-sans-serif,system-ui">{h(label)}</div>
        <div style="flex:1;color:#111827;font:400 13px/1.5 ui-sans-serif,system-ui">{value}</div>
      </div>
    """

def format_support_modal(name: str | None, data: dict) -> str:
    if not data:
        return section_header("Requirement (i): Support Modal",
                              "Given the Support button (question mark), ensure the modal contains “Chat with us”, “FAQs”, “Contact support” and “WhatsApp”.") + \
               key_val_row("Results File", f"<code>{h(name or 'N/A')}</code>") + \
               key_val_row("Status", pill("NO DATA", "fail")) + "</section>"

    observed = []
    for it in data.get("observed", []):
        txt = it.get("text") or it.get("testid")
        if txt:
            observed.append(txt)

    expected = data.get("required_sections", ["Chat with us","FAQs","Contact support","WhatsApp"])
    count = f"{len(observed)}/{len(expected)}"
    status = pill("PASSED", "ok") if len(observed) == len(expected) else pill("FAILED", "fail")

    desc = ("Given the Support button part of the SUT’s header (question mark icon), "
            "ensure the modal that opens contains “Chat with us”, “FAQs”, “Contact support” and “WhatsApp”.")
    html_block = section_header("Requirement (i): Support Modal", desc)
    html_block += key_val_row("Results File", f"<code>{h(name)}</code>")
    html_block += key_val_row("Timestamp", h(data.get("timestamp","N/A")))
    html_block += key_val_row("Expected Sections", h(", ".join(expected)))
    html_block += key_val_row("Observed Sections", h(", ".join(observed)) or "—")
    html_block += key_val_row("Count", h(count))
    html_block += key_val_row("Status", status)
    html_block += "</section>"
    return html_block

def format_search_category(name: str | None, data: dict) -> str:
    if not data:
        return section_header("Requirement (ii): Search Category",
                              "Given a game category (e.g., Crosswords), ensure typing it in the Search lists the category in the dialog.") + \
               key_val_row("Results File", f"<code>{h(name or 'N/A')}</code>") + \
               key_val_row("Status", pill("NO DATA", "fail")) + "</section>"

    items = data.get("strict_items", [])
    count = len(items)
    examples = ", ".join(items[:5]) + ("..." if len(items) > 5 else "")
    status = pill("PASSED", "ok") if count >= 10 else pill("PARTIAL", "warn")

    desc = ("Given a game category (e.g., Crosswords), ensure that typing the string in the Search component "
            "lists the category in the search dialog (and many results in the results page).")
    html_block = section_header("Requirement (ii): Search Category", desc)
    html_block += key_val_row("Results File", f"<code>{h(name)}</code>")
    html_block += key_val_row("Timestamp", h(data.get("timestamp","N/A")))
    html_block += key_val_row("Category", h(data.get("category","N/A")))
    html_block += key_val_row("Items Found", h(count))
    html_block += key_val_row("Example Items", h(examples) if examples else "—")
    html_block += key_val_row("Status", status)
    html_block += "</section>"
    return html_block

def format_best_games(name: str | None, data: dict) -> str:
    if not data:
        return section_header("Requirement (iii): Best Games",
                              "Given a list of “Best Games”, ensure they are listed after accessing the “Best” section.") + \
               key_val_row("Results File", f"<code>{h(name or 'N/A')}</code>") + \
               key_val_row("Status", pill("NO DATA", "fail")) + "</section>"

    games = data.get("games") or data.get("best_games") or data.get("items") or []
    count = len(games)
    examples = ", ".join(games[:10]) + ("..." if len(games) > 10 else "")

    html_block = section_header("Requirement (iii): Best Games",
                                "Given a list of “Best Games”, ensure all are listed after opening the “Best” section.")
    html_block += key_val_row("Results File", f"<code>{h(name)}</code>")
    html_block += key_val_row("Timestamp", h(data.get("timestamp","N/A")))
    html_block += key_val_row("Games Listed", h(count))
    html_block += key_val_row("Example Titles", h(examples) if examples else "—")
    html_block += key_val_row("Status", pill("PASSED","ok") if count > 0 else pill("FAILED","fail"))
    html_block += "</section>"
    return html_block

def main():
    os.makedirs(ARTIFACTS_DIR, exist_ok=True)

    # Collect sections
    sup_name, sup_data = load_latest("support_modal_sections_*.json")
    sea_name, sea_data = load_latest("search_*_results_*.json")
    # Accept both your new JSON or the existing best_games.json
    best_name, best_data = load_latest("best_games*.json")

    # Compose HTML
    head = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>Arkadium Automated Test Report</title>
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <style>
    body {{ margin:24px auto; max-width:980px; padding:0 16px; background:#ffffff; color:#111827; }}
    code {{ background:#f3f4f6; padding:2px 4px; border-radius:4px; }}
    a {{ color:#2563eb; text-decoration:none; }}
    a:hover {{ text-decoration:underline; }}
  </style>
</head>
<body>
  <header style="margin-bottom:24px">
    <h1 style="margin:0 0 6px 0;font:800 28px/1.2 ui-sans-serif,system-ui">Arkadium Automated Test Report</h1>
    <div style="color:#6b7280;font:400 13px/1.6 ui-sans-serif,system-ui">
      Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
    </div>
  </header>
"""
    body = []
    body.append(format_support_modal(sup_name, sup_data))
    body.append(format_search_category(sea_name, sea_data))
    body.append(format_best_games(best_name, best_data))

    # Link list of raw artifacts at the end
    links = []
    for pattern in ["support_modal_sections_*.json", "search_*_results_*.json", "best_games*.json",
                    "support_modal_evidence_*.png", "search_*_final_*.png", "search_*_results_*.png", "best_section*.png", "best_games.json"]:
        for fp in sorted(glob(os.path.join(ARTIFACTS_DIR, pattern))):
            name = os.path.basename(fp)
            links.append(f'<li><a href="{h(os.path.join(ARTIFACTS_DIR, name))}">{h(name)}</a></li>')

    tail = f"""
  <section style="margin:24px 0">
    <h2 style="margin:0 0 8px 0;font:700 18px/1.3 ui-sans-serif,system-ui">Artifacts</h2>
    <ul style="margin:8px 0 0 16px">{''.join(links) or '<li>No artifacts found</li>'}</ul>
  </section>

  <footer style="margin:32px 0 16px 0;color:#9ca3af;font:400 12px/1.6 ui-sans-serif,system-ui">
    © {datetime.now().year} – UI E2E Evidence Report
  </footer>
</body>
</html>
"""
    with open(REPORT_HTML, "w", encoding="utf-8") as f:
        f.write(head + "".join(body) + tail)

    print(f"✅ HTML report generated at: {REPORT_HTML}")

if __name__ == "__main__":
    main()
