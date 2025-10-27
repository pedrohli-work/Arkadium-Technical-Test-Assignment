# Test Cases – SCN-GAME-02

**Scenario:** SCN-GAME-02  
**Prepared by:** Pedro Henrique Li (QA — Manual)  
**Language:** English (US)  

---

<details id="tc_game02_001">
<summary><b>TC_GAME02_001 – Open Print modal; timer pauses; options visible</b></summary>

**Test Scenario:** (SCN-GAME-02) 
Print & Legibility  
**Priority:** P0  
**Comments:** Short clip recommended

**Pre-requisites:**  
Game view loaded; 
Timer running

**Test Steps:**  
1) Click Print on the action toolbar. 
2) Observe timer and modal contents.

**Test Data:**  


**Expected Result (ER):**  
- Print modal opens; 
- Timer pauses; 
- Options for Mode, Layout, Font size, Ink Saver, and Build PDF are visible and enabled.

</details>

---

<details id="tc_game02_002">
<summary><b>TC_GAME02_002 – Close/cancel Print modal; timer resumes</b></summary>

**Test Scenario:** (SCN-GAME-02) 
Print & Legibility  
**Priority:** P0  
**Comments:** 

**Pre-requisites:**  
TC_GAME02_001

**Test Steps:**  
1) Close via X or Esc.

**Test Data:**  


**Expected Result (ER):**  
- Modal closes cleanly; 
- Timer resumes; 
- No change to puzzle state.

</details>

---

<details id="tc_game02_003">
<summary><b>TC_GAME02_003 – Blank Puzzle × Right-handed × Normal × Ink Saver OFF</b></summary>

**Test Scenario:** (SCN-GAME-02) 
Print & Legibility  
**Priority:** P0  
**Comments:** Save PDF filename

**Pre-requisites:**  
Puzzle started; 
At least one word partially filled

**Test Steps:**  
1) Open Print. 
2) Select Blank Puzzle. 
3) Layout: Right-handed. 
4) Font: Normal. 
5) Ink Saver: OFF. 
6) Click Build PDF and open it.

**Test Data:**  


**Expected Result (ER):**  
- PDF generates and opens; 
- No user entries printed; 
- Clues on the right; 
- Normal font size; 
- Tones unchanged (Ink Saver OFF); 
- No clipped content; 
- Margins correct.

</details>

---

<details id="tc_game02_004">
<summary><b>TC_GAME02_004 – With My Entries × Left-handed × Small × Ink Saver OFF</b></summary>

**Test Scenario:** (SCN-GAME-02) 
Print & Legibility  
**Priority:** P0  
**Comments:** Screenshot differences vs Normal

**Pre-requisites:**  
Puzzle with several letters entered

**Test Steps:**  
1) Open Print. 
2) Select With My Entries. 
3) Layout: Left-handed. 
4) Font: Small. 
5) Ink Saver: OFF. 
6) Build PDF and open.

**Test Data:**  
A few filled words

**Expected Result (ER):**  
- PDF shows the user’s letters in the grid; 
- Clues on the left; 
- Small font size clearly smaller than Normal; 
- No truncation/clipping; 
- Margins correct.

</details>

---

<details id="tc_game02_005">
<summary><b>TC_GAME02_005 – With Solution × Large Print (layout)</b></summary>

**Test Scenario:** (SCN-GAME-02) 
Print & Legibility  
**Priority:** P0  
**Comments:** Verify both grid & clues enlarged

**Pre-requisites:**  
Puzzle loaded (entries optional)

**Test Steps:**  
1) Open Print. 
2) Select With Solution. 
3) Layout: Large Print. 
4) Build PDF and open.

**Test Data:**  


**Expected Result (ER):**  
- All solutions appear; 
- Large Print increases both grid and clue text size; 
- Layout fits page(s) without clipping; 
- Legibility improved.

</details>

---

<details id="tc_game02_006">
<summary><b>TC_GAME02_006 – Ink Saver ON (baseline effect)</b></summary>

**Test Scenario:** (SCN-GAME-02) 
Print & Legibility  
**Priority:** P0  
**Comments:** Compare vs TC_GAME02_003

**Pre-requisites:**  
Any mode/layout; 
Ink Saver adjustable

**Test Steps:**  
1) Open Print. 
2) Choose any Mode (e.g., Blank). 
3) Toggle Ink Saver ON (default level). 
4) Build PDF and open.

**Test Data:**  


**Expected Result (ER):**  
- PDF tones are lighter (reduced ink usage) while preserving readability; 
- Lines/black cells not lost; 
- Content intact.

</details>

---

<details id="tc_game02_007">
<summary><b>TC_GAME02_007 – Ink Saver slider — Min vs Max</b></summary>

**Test Scenario:** (SCN-GAME-02) 
Print & Legibility  
**Priority:** P0  
**Comments:** Attach two PDFs

**Pre-requisites:**  
Any mode/layout

**Test Steps:**  
1) Open Print. 
2) Set Ink Saver to minimum, Build PDF. 
3) Set Ink Saver to maximum, Build PDF.

**Test Data:**  


**Expected Result (ER):**  
- Min: subtle/light reduction; 
- Max: strongest reduction but still legible; 
- No elements disappear; 
- No excessive faintness.

</details>

---

<details id="tc_game02_008">
<summary><b>TC_GAME02_008 – Font size: Normal vs Small (clue legibility)</b></summary>

**Test Scenario:** (SCN-GAME-02) 
Print & Legibility  
**Priority:** P0  
**Comments:** Compare side-by-side

**Pre-requisites:**  
Entries optional

**Test Steps:**  
1) Open Print. 
2) Layout: Right-handed. 
3) Font: Normal, Build PDF. 
4) Font: Small, Build PDF.

**Test Data:**  


**Expected Result (ER):**  
- Small < Normal in clue text; 
- Both remain readable; 
- No truncation of long clues; 
- Line wrapping correct.

</details>

---

<details id="tc_game02_009">
<summary><b>TC_GAME02_009 – Layout: Right-handed vs Left-handed (panels placement)</b></summary>

**Test Scenario:** (SCN-GAME-02) 
Print & Legibility  
**Priority:** P0  
**Comments:** 

**Pre-requisites:**  
Entries optional

**Test Steps:**  
1) Open Print. 
2) Right-handed, Build PDF. 
3) Left-handed, Build PDF.

**Test Data:**  


**Expected Result (ER):**  
- Clue panel appears right in Right-handed; 
- Left in Left-handed; 
- Grid alignment consistent; 
- Margins valid in both.

</details>

---

<details id="tc_game02_010">
<summary><b>TC_GAME02_010 – Long clues — wrapping and no truncation</b></summary>

**Test Scenario:** (SCN-GAME-02) 
Print & Legibility  
**Priority:** P0  
**Comments:** Screenshot a long clue

**Pre-requisites:**  
Prefer a puzzle with long clues (or choose “With Solution”)

**Test Steps:**  
1) Open Print. 
2) Pick a Mode that prints clues (e.g., With Solution). 
3) Font: Normal. 
4) Build PDF and review long clues.

**Test Data:**  
Long clues present

**Expected Result (ER):**  
- Long clues wrap to the next line; 
- No cut-off at page edge; 
- No overlap with grid; 
- Hyphenation/line-breaks are clean.

</details>

---

<details id="tc_game02_011">
<summary><b>TC_GAME02_011 – Pagination — multi-page layout integrity</b></summary>

**Test Scenario:** (SCN-GAME-02) 
Print & Legibility  
**Priority:** P0  
**Comments:** Note # of pages

**Pre-requisites:**  
Puzzle that produces ≥2 pages (e.g., With Solution, Large Print)

**Test Steps:**  
1) Open Print. 
2) With Solution + Large Print. 
3) Build PDF. 
4) Scroll all pages.

**Test Data:**  


**Expected Result (ER):**  
- No clipping across page breaks; 
- Sections start at clean boundaries; 
- Headers/footers consistent (if present).

</details>

---

<details id="tc_game02_012">
<summary><b>TC_GAME02_012 – File generation & opening behavior</b></summary>

**Test Scenario:** (SCN-GAME-02) 
Print & Legibility  
**Priority:** P0  
**Comments:** Record filename/location

**Pre-requisites:**  
Pop-ups/downloads allowed

**Test Steps:**  
1) Build PDF with any settings. 
2) Observe browser behavior (open/download). 
3) Open the file.

**Test Data:**  


**Expected Result (ER):**  
- PDF is generated successfully; 
- Either opens in viewer or downloads and opens on click; 
- No error dialogs; 
- File is readable.

</details>

---

<details id="tc_game02_013">
<summary><b>TC_GAME02_013 – Print output independent of on-screen zoom</b></summary>

**Test Scenario:** (SCN-GAME-02) 
Print & Legibility  
**Priority:** P0  
**Comments:** Visual compare; sizes may differ but layout must match

**Pre-requisites:**  
Two runs: one at 100% zoom; one at 200% zoom

**Test Steps:**  
1) Set on-screen zoom to 100%. 
2) With My Entries, pick a layout, Build PDF (save A). 
3) Set on-screen zoom to 200%. 
4) Same Print settings, Build PDF (save B).

**Test Data:**  
Two PDFs (A vs B)

**Expected Result (ER):**  
- PDFs A and B show the same layout and sizing (no dependence on on-screen zoom); 
- Only content/options affect output.

</details>

---

<details id="tc_game02_014">
<summary><b>TC_GAME02_014 – Mode boundaries — Blank vs With My Entries vs With Solution</b></summary>

**Test Scenario:** (SCN-GAME-02) 
Print & Legibility  
**Priority:** P0  
**Comments:** Quick 3-PDF check

**Pre-requisites:**  
Puzzle with some entries

**Test Steps:**  
1) Blank Puzzle → Build PDF. 
2) With My Entries → Build PDF. 
3) With Solution → Build PDF.

**Test Data:**  


**Expected Result (ER):**  
- Blank: no letters; 
- My Entries: 
- Only user letters; 
- Solution: all letters. No cross-contamination between modes.

</details>

---

<details id="tc_game02_015">
<summary><b>TC_GAME02_015 – Build PDF button enablement & error handling</b></summary>

**Test Scenario:** (SCN-GAME-02) 
Print & Legibility  
**Priority:** P0  
**Comments:** Only verify if an error occurs

**Pre-requisites:**  
Print modal open

**Test Steps:**  
1) Observe Build PDF initial state. 
2) Change each option (Mode, Layout, Font, Ink Saver). 
3) Click Build PDF.

**Test Data:**  


**Expected Result (ER):**  
- Build PDF is enabled when a valid combination is selected (often defaulted). 
If generation fails, user sees a clear error and the app remains stable.

</details>

---

<details id="tc_game02_016">
<summary><b>TC_GAME02_016 – Large Print increases both grid and clues</b></summary>

**Test Scenario:** (SCN-GAME-02) 
Print & Legibility  
**Priority:** P0  
**Comments:** Compare vs TC_GAME02_003

**Pre-requisites:**  
Print modal open

**Test Steps:**  
1) Layout: Large Print; Font: Normal. 
2) Build PDF.

**Test Data:**  


**Expected Result (ER):**  
- Grid cells and clue text are both enlarged vs non-Large layouts; 
- No clipping introduced.

</details>

---

<details id="tc_game02_017">
<summary><b>TC_GAME02_017 – Return from Print preserves in-game state</b></summary>

**Test Scenario:** (SCN-GAME-02) 
Print & Legibility  
**Priority:** P0  
**Comments:** Confirms no side-effects

**Pre-requisites:**  
Any puzzle state

**Test Steps:**  
1) Open Print. 
2) Close without generating. 
3) Interact with grid (type one letter).

**Test Data:**  
Letter “X”

**Expected Result (ER):**  
- Returning from Print does not alter grid entries or selection; 
- Caret and puzzle state remain intact; 
- Timer resumes.

</details>

---

**Document version:** 1.0  
📅 **Last updated:** 2025-10-26  
✍️ **Author:** Pedro Henrique Li – QA Engineer
