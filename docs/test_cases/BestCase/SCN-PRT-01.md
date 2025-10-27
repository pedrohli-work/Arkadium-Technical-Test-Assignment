# Test Cases – SCN-PRT-01

**Scenario:** SCN-PRT-01  
**Prepared by:** Pedro Henrique Li (QA — Manual)  
**Language:** English (US)  

---

<details id="tc_prt01_001">
<summary><b>TC_PRT01_001 – Matrix driver — enumerate all combinations</b></summary>

**Test Scenario:** (SCN-PRT-01) 
Print Matrix  
**Priority:** P2  
**Comments:** This case drives the matrix; verification oracles are covered by cases below

**Pre-requisites:**  
Print modal available

**Test Steps:**  
1) In Print, iterate Mode × Layout × Font Size × Ink Saver levels. 
2) Build a PDF for each combination and log filename + settings.

**Test Data:**  
Modes: Blank / My Entries / Solution; 
Layouts: Right-handed / Left-handed / Large Print; 
Font: Normal / Small; Ink Saver: 0% / 50% / 100%

**Expected Result (ER):**  
- All requested PDFs are generated without error; 
- Filenames (or notes) map unambiguously to the chosen settings; 
- No crashes or freezes.

</details>

---

<details id="tc_prt01_002">
<summary><b>TC_PRT01_002 – Blank × Right-handed × Normal × Ink Saver 0%</b></summary>

**Test Scenario:** (SCN-PRT-01) 
Print Matrix  
**Priority:** P2  
**Comments:** Baseline for Blank output

**Pre-requisites:**  
Open a puzzle

**Test Steps:**  
1) Open Print. 
2) Select Blank; Right-handed; Normal; Ink Saver 0%. 
3) Build PDF.

**Test Data:**  


**Expected Result (ER):**  
- PDF shows empty grid cells (no letters); 
- Across/Down clue lists present; 
- Clues positioned per Right-handed layout; 
- Legible at Normal size.

</details>

---

<details id="tc_prt01_003">
<summary><b>TC_PRT01_003 – Blank × Left-handed × Normal × Ink Saver 0%</b></summary>

**Test Scenario:** (SCN-PRT-01) 
Print Matrix  
**Priority:** P2  
**Comments:** Layout position oracle

**Pre-requisites:**  
Print modal open

**Test Steps:**  
1) Select Blank; Left-handed; Normal; Ink Saver 0%. 
2) Build PDF.

**Test Data:**  


**Expected Result (ER):**  
- Clues appear on the left (per Left-handed design) 
and grid position swaps accordingly; 
- Content matches Blank rules; no truncation.

</details>

---

<details id="tc_prt01_004">
<summary><b>TC_PRT01_004 – Blank × Large Print × Small font × Ink Saver 0%</b></summary>

**Test Scenario:** (SCN-PRT-01) 
Print Matrix  
**Priority:** P2  
**Comments:** Document observed interaction if “Small” is overridden by Large Print

**Pre-requisites:**  
Print modal open

**Test Steps:**  
1) Select Blank; Large Print; Small; Ink Saver 0%. 
2) Build PDF.

**Test Data:**  


**Expected Result (ER):**  
- “Large Print” layout increases grid/clues footprint; 
- Small font selection produces visibly smaller 
text than Normal within that layout; 
- Still readable.

</details>

---

<details id="tc_prt01_005">
<summary><b>TC_PRT01_005 – My Entries — partially filled puzzle renders only typed letters</b></summary>

**Test Scenario:** (SCN-PRT-01) 
Print Matrix  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
In-progress puzzle with several entries

**Test Steps:**  
1) Open Print. 
2) Select My Entries; Right-handed; Normal; 0%. 
3) Build PDF.

**Test Data:**  
Typed letters in various words

**Expected Result (ER):**  
- PDF shows only the letters the user entered; 
- Empty cells remain blank; 
- No auto-completion; 
- Clue lists unchanged.

</details>

---

<details id="tc_prt01_006">
<summary><b>TC_PRT01_006 – My Entries — revealed letters styling (document rule)</b></summary>

**Test Scenario:** (SCN-PRT-01) 
Print Matrix  
**Priority:** P2  
**Comments:** Document observed rule for reveal styling

**Pre-requisites:**  
In-progress puzzle with at least one Revealed letter

**Test Steps:**  
1) Use Reveal letter on a cell. 
2) Print My Entries (any layout).

**Test Data:**  


**Expected Result (ER):**  
- Document observed rule: revealed letters either print 
as normal letters or with distinct styling/legend; 
- No duplicate/misplaced glyphs.

</details>

---

<details id="tc_prt01_007">
<summary><b>TC_PRT01_007 – Solution — full answers, no blanks, consistent key</b></summary>

**Test Scenario:** (SCN-PRT-01) 
Print Matrix  
**Priority:** P2  
**Comments:** Primary correctness oracle

**Pre-requisites:**  
Puzzle loaded

**Test Steps:**  
1) Open Print. 
2) Select With Solution; Right-handed; Normal; 0%. 
3) Build PDF.

**Test Data:**  


**Expected Result (ER):**  
- All grid cells for words are filled with correct letters; 
- No blanks; 
- Clue numbering and answers align; 
- If a legend is used, it matches styling.

</details>

---

<details id="tc_prt01_008">
<summary><b>TC_PRT01_008 – Font size comparison — Normal vs Small</b></summary>

**Test Scenario:** (SCN-PRT-01) 
Print Matrix  
**Priority:** P2  
**Comments:** Use the same layout and mode to isolate font delta

**Pre-requisites:**  
Any mode

**Test Steps:**  
1) Print with Normal. 
2) Print with Small. 
3) Compare PDFs.

**Test Data:**  


**Expected Result (ER):**  
- Text (clues/labels) in Small is visibly smaller than in Normal; 
- Grid numbering remains readable in both; 
- No overlap.

</details>

---

<details id="tc_prt01_009">
<summary><b>TC_PRT01_009 – Ink Saver extremes — 0% vs 100% density</b></summary>

**Test Scenario:** (SCN-PRT-01) 
Print Matrix  
**Priority:** P2  
**Comments:** Add 50% as a spot-check if needed

**Pre-requisites:**  
Any mode/layout

**Test Steps:**  
1) Print with Ink Saver 0%. 
2) Print with Ink Saver 100%. 
3) Compare.

**Test Data:**  


**Expected Result (ER):**  
- Ink Saver increases line/letter lightness at higher levels; 
- Both remain legible; 
- No elements disappear; 
- Check contrast sufficiency.

</details>

---

<details id="tc_prt01_010">
<summary><b>TC_PRT01_010 – Long clue wrapping and multi-line rendering</b></summary>

**Test Scenario:** (SCN-PRT-01) 
Print Matrix  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Puzzle with at least one long clue

**Test Steps:**  
1) Ensure long clues exist. 
2) Print any mode.

**Test Data:**  


**Expected Result (ER):**  
- Long clues wrap to subsequent lines cleanly; 
- No truncation or overlap; 
- Numbering aligns with text; 
- No off-page spill.

</details>

---

<details id="tc_prt01_011">
<summary><b>TC_PRT01_011 – Pagination — grid + clues across multiple pages</b></summary>

**Test Scenario:** (SCN-PRT-01) 
Print Matrix  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Any mode producing 2+ pages

**Test Steps:**  
1) Choose settings that produce multi-page output. 
2) Build PDF.

**Test Data:**  


**Expected Result (ER):**  
- Page breaks do not cut the grid or a line of clues mid-line; 
- Headers/footers (if present) repeat consistently; 
- Page count sensible.

</details>

---

<details id="tc_prt01_012">
<summary><b>TC_PRT01_012 – Right- vs Left-handed clue placement correctness</b></summary>

**Test Scenario:** (SCN-PRT-01) 
Print Matrix  
**Priority:** P2  
**Comments:** Do not duplicate full content checks here

**Pre-requisites:**  
Any mode

**Test Steps:**  
1) Print Right-handed; then Left-handed. 
2) Compare placement.

**Test Data:**  


**Expected Result (ER):**  
- Right-handed: clues on the right of grid (or as per design). 
- Left-handed: clues on the left; 
- Grid and clue lists swap positions appropriately.

</details>

---

<details id="tc_prt01_013">
<summary><b>TC_PRT01_013 – Large Print layout — increased sizing and spacing</b></summary>

**Test Scenario:** (SCN-PRT-01) 
Print Matrix  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Select Large Print layout

**Test Steps:**  
1) Print Large Print; Normal; 0%.

**Test Data:**  


**Expected Result (ER):**  
- Grid cells, numbering, and clue text 
are larger than non-Large-Print baseline; 
- Spacing prevents collisions; remains within page margins.

</details>

---

<details id="tc_prt01_014">
<summary><b>TC_PRT01_014 – Pencil/Notes interaction (document rule)</b></summary>

**Test Scenario:** (SCN-PRT-01) 
Print Matrix  
**Priority:** P2  
**Comments:** Document observed rule; feature may not exist

**Pre-requisites:**  
If Pencil/Notes feature exists and is ON

**Test Steps:**  
1) Enable Pencil/Notes. 
2) Add few notes. 
3) Print My Entries.

**Test Data:**  
Notes in select cells

**Expected Result (ER):**  
- Document observed rule: notes are either printed (distinct style) 
or suppressed per design; 
- No corruption of grid letters.

</details>

---

<details id="tc_prt01_015">
<summary><b>TC_PRT01_015 – Zoom independence — on-screen zoom does not affect PDF</b></summary>

**Test Scenario:** (SCN-PRT-01) 
Print Matrix  
**Priority:** P2  
**Comments:** Baseline comparison with SCN-GAME-02

**Pre-requisites:**  
On-screen zoom set to 200%

**Test Steps:**  
1) Set browser/canvas zoom to 200%. 
2) Print any mode.

**Test Data:**  


**Expected Result (ER):**  
- PDF layout, scaling, and clarity are identical to 
a 100% on-screen zoom baseline; 
- No clipped edges or oversized elements.

</details>

---

<details id="tc_prt01_016">
<summary><b>TC_PRT01_016 – Consecutive builds do not cross-contaminate settings</b></summary>

**Test Scenario:** (SCN-PRT-01) 
Print Matrix  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Print modal open

**Test Steps:**  
1) Print A (e.g., Solution/Right/Normal/0%). 
2) Change to B (e.g., Blank/Left/Small/100%). 
3) Print B.

**Test Data:**  


**Expected Result (ER):**  
- Each PDF reflects only its selected settings; 
- No leakage from previous build; 
- Control states update reliably between runs.

</details>

---

<details id="tc_prt01_017">
<summary><b>TC_PRT01_017 – State dependency — in-progress vs completed puzzle</b></summary>

**Test Scenario:** (SCN-PRT-01) 
Print Matrix  
**Priority:** P2  
**Comments:** Document if policy differs

**Pre-requisites:**  
One in-progress save; one completed state

**Test Steps:**  
1) Print My Entries while in-progress. 
2) Complete puzzle. 
3) Print My Entries again.

**Test Data:**  


**Expected Result (ER):**  
- In-progress prints only current entries; 
- Post-completion print still shows user 
entries (not the full solution) for My Entries mode; 
- Solution mode remains full answers.

</details>

---

<details id="tc_prt01_018">
<summary><b>TC_PRT01_018 – PDF integrity — file opens, no corruption</b></summary>

**Test Scenario:** (SCN-PRT-01) 
Print Matrix  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Any generated PDF

**Test Steps:**  
1) Open the generated PDF in a viewer. 
2) Inspect pages.

**Test Data:**  


**Expected Result (ER):**  
- PDF opens without errors; 
- All pages render; 
- No missing fonts/encoding issues; 
- Selectable text where expected.

</details>

---

**Document version:** 1.0  
📅 **Last updated:** 2025-10-26  
✍️ **Author:** Pedro Henrique Li – QA Engineer
