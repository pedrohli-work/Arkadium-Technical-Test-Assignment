# 🧩 Arkadium QA Engineer Technical Assignment

Manual QA and Automated validation suite for **Arkadium’s web games platform**:

**Manual Testing**
1. A list of features you identified for the SUT.  
2. Test plan for the **worst-case scenario**.  
3. Test plan for the **best-case scenario**.  
4. A list of bugs or unexpected behaviors you identified, if any.  
5. A document with any observations or comments you might have, if any.  

The repository includes:  
Docs folder with(Manual Testing Artifacts):  
1. Test Plan  
2. Test Scenarios(Worst and Best)  
3. Test Cases(Worst and Best)  

---

**Automated Testing**
1. **Support Modal (Requirement i)** – Verify modal sections: **“Chat with us”, “FAQs”, “Contact support”, “WhatsApp”**.  
2. **Search Category (Requirement ii)** – Verify the search dialog and results for a category (e.g., **“Crosswords”**).  
3. **Best Games Listing (Requirement iii)** – Verify the **Best** section lists a non-trivial set of games.

The repository includes:  

- Playwright + Pytest automation  
- Reusable Page Object Model (POM) helpers  
- Evidence collection (screenshots + JSON + HTML report)  
- Environment toggle system (`.env`)  
- Optional CI preservation of artifacts

---

## 📁 Repository Structure

.  
├── docs/ # Test Plan, Test Scenarios, Test Cases  
├── artifacts/ # Screenshots, JSON evidence, HTML report  
├── pages/ # Page Object Models (Header, SupportModal, etc.)  
├── tests/ # Automated test scripts  
│ ├── test_support_modal.py  
│ ├── test_search_category.py  
│ └── test_best_games.py  
├── utils/ # Logging, waits, base helpers  
├── conftest.py # Pytest fixtures (browser/context/page setup)  
├── requirements.txt # Python dependencies  
├── .env # Runtime configuration  
├── generate_report_html.py # Builds HTML summary from JSON artifacts  
└── README.md

---

## ⚙️ Setup & Execution

### 1) Create and activate a virtual environment

```bash
python -m venv .venv
# macOS/Linux
. .venv/bin/activate
# Windows PowerShell
# .venv\Scripts\Activate.ps1
# Windows CMD
# .venv\Scripts\activate.bat
```

### 2) Install dependencies and browsers

```bash
pip install -r requirements.txt
python -m playwright install --with-deps
```

### 3) Configure runtime

Create or edit a .env file in the repo root:

| Key | Description | Example |
|-----|--------------|---------|
| BASE_URL | Base site under test | https://www.arkadium.com |
| HEADLESS | Run headless (true in CI) | true |
| TIMEOUT | Default action timeout (ms) | 15000 |
| EVIDENCE | Record videos/screenshots | 1 |
| BLOCK_3P | Block third-party assets (optional) | false |
| PRESERVE_ARTIFACTS | Keep previous artifacts between runs | 1 |

> **Tip:** Because pytest_sessionstart runs very early, if you want to guarantee preservation across runs, export in the shell when running locally:
> - macOS/Linux: `PRESERVE_ARTIFACTS=1 pytest -q`
> - PowerShell: `$env:PRESERVE_ARTIFACTS="1"; pytest -q`
> - CMD: `set PRESERVE_ARTIFACTS=1 && pytest -q`

### 4) Run tests

```bash
# All tests
pytest -q

# Individual groups
Support “?”: pytest tests/test_support_modal.py -q
Search “Crosswords”: pytest tests/test_search_category.py -q 
Best Games: pytest tests/test_best_games.py -q 
```

### 5) Generate the consolidated HTML report

```bash
# Builds artifacts/test_report_summary.html from JSON evidence
python generate_report_html.py
```

**Output:** `artifacts/test_report_summary.html`

(Optionally) Pytest HTML or Allure reports:

```bash
pytest -v --html=reports/report.html --self-contained-html
pytest -v --alluredir=reports/allure-results
allure serve reports/allure-results
```

---

## 🧾 Scenarios & Evidence

### (i) Support Modal

**Given** the Support button (question mark icon) in the header,  
**When** it is clicked,  
**Then** the modal must contain: Chat with us, FAQs, Contact support, WhatsApp.

**Evidence produced by the tests:**

- PNG: `artifacts/support_modal_evidence_<tag>.png`
- JSON: `artifacts/support_modal_sections_<tag>.json`

---

### (ii) Search Category

**Given** a game category (e.g., Crosswords),  
**When** it is typed into the search box,  
**Then** the category appears in the dialog and the results page shows many matching items.

**Evidence produced by the tests:**

- PNG: `artifacts/search_<category>_results_<tag>.png`
- JSON: `artifacts/search_<category>_results_<tag>.json`

---

### (iii) Best Games

**Given** a list of Best Games,  
**When** the Best section is opened,  
**Then** a non-trivial number of games are listed (JSON saved for review).

**Evidence produced by the tests:**

- PNG: `artifacts/best_section_<tag>.png` (optional)
- JSON: `artifacts/best_games.json`

> Filenames include a timestamp or RUN_TAG (if provided) to prevent overwrites.

---

## ✅ Assignment Deliverables Mapping

| Requirement | Deliverable | Provided |
|--------------|-------------|-----------|
| (i) Repository containing tests and helpers | Test scripts + POM helpers | ✅ Yes |
| (ii) Setup steps to install deps & execute tests | This README (Setup & Execution section) | ✅ Yes |
| (iii) Test execution report with observed issues/failures | artifacts/test_report_summary.html | ✅ Yes (auto-generated from JSONs) |
| (iv) Observations / comments (risks, trade-offs, improvements) | “Design Notes & Test Strategy” (above) | ✅ Yes |

---

## 🔍 Known Risks & Mitigations

- **Live content variability:** Titles and counts may change over time.  
  _Mitigation:_ Assert in safe ranges; store JSON evidence for manual checks.
- **Third-party assets (fonts/ads):** Blocking may affect visuals or counts.  
  _Mitigation:_ `BLOCK_3P=false` by default for UI validations.
- **Timeouts:** Public sites can be slow under CI load.  
  _Mitigation:_ Recommend `TIMEOUT=15000–20000` in CI; use env to centralize.

---

## 🧾 References

- Playwright (Python) – https://playwright.dev/python/docs/intro
- Pytest – https://docs.pytest.org/
- Allure – https://docs.qameta.io/allure/

---

**Author:** PedroLi  
**Submission:** 2025/10/26  
**Role:** Games QA Engineer Technical Test – Arkadium
