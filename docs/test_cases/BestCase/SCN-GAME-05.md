# Test Cases – SCN-GAME-05

**Scenario:** SCN-GAME-05  
**Prepared by:** Pedro Henrique Li (QA — Manual)  
**Language:** English (US)  

---

<details id="tc_game05_001">
<summary><b>TC_GAME05_001 – Zoom in (125/150/200%) preserves active cell focus</b></summary>

**Test Scenario:** (SCN-GAME-05) 
Zoom & Focus  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Game loaded; 
A specific cell selected (note coordinates)

**Test Steps:**  
1) Zoom in to 125%. 
2) Type one letter. 
3) Zoom to 150%, then 200%. 
4) Type one letter after each change.

**Test Data:**  


**Expected Result (ER):**  
- Active cell remains in view and retains caret focus after each zoom; 
- Typed characters go into the same cell/word; 
- No stray focus.

</details>

---

<details id="tc_game05_002">
<summary><b>TC_GAME05_002 – Zoom out to 100% restores view without losing selection</b></summary>

**Test Scenario:** (SCN-GAME-05) 
Zoom & Focus  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Game loaded; 
Cell selected

**Test Steps:**  
1) Zoom in to 150%. 
2) Zoom out to 100%. 
3) Type one letter.

**Test Data:**  


**Expected Result (ER):**  
- Selection/word highlight and caret persist across zoom out; 
- Typing continues in the intended cell.

</details>

---

<details id="tc_game05_003">
<summary><b>TC_GAME05_003 – Clue→grid sync after zoom changes</b></summary>

**Test Scenario:** (SCN-GAME-05) 
Zoom & Focus  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Game loaded; 
List of clues visible

**Test Steps:**  
1) Zoom to 150%. 
2) Click an Across clue. 
3) Click a Down clue.

**Test Data:**  


**Expected Result (ER):**  
- Caret jumps to the correct start cell for each clicked clue; 
- Active clue and word highlight stay in sync with the grid at the new zoom level.

</details>

---

<details id="tc_game05_004">
<summary><b>TC_GAME05_004 – Keyboard navigation stable after zoom</b></summary>

**Test Scenario:** (SCN-GAME-05) 
Zoom & Focus  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Game loaded; 
Zoom to 150%

**Test Steps:**  
1) With a word active, use → to advance; ← to go back. 
2) Use Tab to next clue; Shift+Tab to previous.

**Test Data:**  


**Expected Result (ER):**  
- Arrow keys move caret within the word; 
- Tab/Shift+Tab change active clue; 
- Focus never leaves the grid due to zoom.

</details>

---

<details id="tc_game05_005">
<summary><b>TC_GAME05_005 – Grid legibility at high zoom (200%)</b></summary>

**Test Scenario:** (SCN-GAME-05) 
Zoom & Focus  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Game loaded

**Test Steps:**  
1) Zoom to 200%. 
2) Inspect cell borders, numbers, and letter glyphs.

**Test Data:**  


**Expected Result (ER):**  
- Cells, numbering, and glyphs remain crisp/readable; 
- No pixelation that impairs play; 
- No UI overlap over the grid.

</details>

---

<details id="tc_game05_006">
<summary><b>TC_GAME05_006 – Grid legibility at low zoom (100%/90% if supported)</b></summary>

**Test Scenario:** (SCN-GAME-05) 
Zoom & Focus  
**Priority:** P1  
**Comments:** Use supported minimum; do not force browser zoom below allowed

**Pre-requisites:**  
Game loaded

**Test Steps:**  
1) Set zoom to 100% (or minimal allowed). 
2) Inspect readability.

**Test Data:**  


**Expected Result (ER):**  
- Grid and clue text remain legible; 
- No truncation or overlap that impairs play.

</details>

---

<details id="tc_game05_007">
<summary><b>TC_GAME05_007 – Pan/scroll at high zoom keeps caret visible</b></summary>

**Test Scenario:** (SCN-GAME-05) 
Zoom & Focus  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Game loaded; 
Zoom 200%; 
Caret in a mid-grid cell

**Test Steps:**  
1) Scroll/pan the grid area. 
2) Click another clue far from current view.

**Test Data:**  


**Expected Result (ER):**  
- Scrolling is smooth; 
- After navigating to a distant clue, the caret auto-centers/scrolls into view; 
- No “lost caret.”

</details>

---

<details id="tc_game05_008">
<summary><b>TC_GAME05_008 – Rapid zoom in/out cycles do not break focus</b></summary>

**Test Scenario:** (SCN-GAME-05) 
Zoom & Focus  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Game loaded; 
Cell selected

**Test Steps:**  
1) Perform 5 quick cycles: 100%→150%→100%. 
2) Type a letter after final state.

**Test Data:**  


**Expected Result (ER):**  
- No focus loss or selection drift after rapid zooming; 
- Typing targets the intended cell/word.

</details>

---

<details id="tc_game05_009">
<summary><b>TC_GAME05_009 – Zoom while switching Across/Down orientation</b></summary>

**Test Scenario:** (SCN-GAME-05) 
Zoom & Focus  
**Priority:** P1  
**Comments:** Shortcut may vary; note actual key

**Pre-requisites:**  
Game loaded; 
Cell selected

**Test Steps:**  
1) Toggle orientation (Space or product shortcut). 
2) Zoom to 150%. 
3) Toggle again.

**Test Data:**  


**Expected Result (ER):**  
- Across/Down toggling keeps the caret in the correct starting position for the active word; 
- Zoom does not desync orientation highlighting.

</details>

---

<details id="tc_game05_010">
<summary><b>TC_GAME05_010 – Viewport resize preserves caret and highlights</b></summary>

**Test Scenario:** (SCN-GAME-05) 
Zoom & Focus  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Game loaded; 
Cell selected

**Test Steps:**  
1) Resize browser window (narrower then wider). 
2) Type a letter.

**Test Data:**  


**Expected Result (ER):**  
- Caret/selection and clue highlights persist; 
- Typing remains in the intended cell; 
- No unintended scroll jumps.

</details>

---

<details id="tc_game05_011">
<summary><b>TC_GAME05_011 – Full Screen enter/exit + zoom — focus continuity</b></summary>

**Test Scenario:** (SCN-GAME-05) 
Zoom & Focus  
**Priority:** P1  
**Comments:** Full Screen deep checks in other scenarios

**Pre-requisites:**  
Game loaded; 
Cell selected

**Test Steps:**  
1) Enter Full Screen. 
2) Zoom to 150%. 
3) Exit Full Screen. 
4) Type a letter.

**Test Data:**  


**Expected Result (ER):**  
- Caret remains on the same cell; 
- Selection/highlights persist; 
- No loss of focus when entering/exiting Full Screen at non-100% zoom.

</details>

---

<details id="tc_game05_012">
<summary><b>TC_GAME05_012 – Focus never moves into ads/side panels when zoomed</b></summary>

**Test Scenario:** (SCN-GAME-05) 
Zoom & Focus  
**Priority:** P1  
**Comments:** Ad focus deep test in ADS-02/A11Y-01

**Pre-requisites:**  
Game loaded; 
Zoom 150%+; 
Ads visible

**Test Steps:**  
1) Use arrow keys and Tab around the grid.

**Test Data:**  


**Expected Result (ER):**  
- Keyboard focus stays within the game surface/predictable UI; 
- It does not jump into ad iframes or off-canvas due to zoom.

</details>

---

<details id="tc_game05_013">
<summary><b>TC_GAME05_013 – Zoom setting persistence after reload (document rule)</b></summary>

**Test Scenario:** (SCN-GAME-05) 
Zoom & Focus  
**Priority:** P1  
**Comments:** Document observed rule; do not force print behavior here

**Pre-requisites:**  
Game loaded; 
Set zoom 150%

**Test Steps:**  
1) Reload the page. 
2) Re-enter the same puzzle.

**Test Data:**  


**Expected Result (ER):**  
- Document observed rule: zoom level persists or resets to default per product design; 
- In either case, grid loads usable and focusable.

</details>

---

<details id="tc_game05_014">
<summary><b>TC_GAME05_014 – Print independence from on-screen zoom (sanity)</b></summary>

**Test Scenario:** (SCN-GAME-05) 
Zoom & Focus  
**Priority:** P1  
**Comments:** Do not duplicate full print matrix; cross-ref SCN-GAME-02

**Pre-requisites:**  
Game loaded; 
Set zoom 200%

**Test Steps:**  
1) Open Print and build any mode. 
2) Review output.

**Test Data:**  


**Expected Result (ER):**  
- Print layout/content is not distorted by current on-screen zoom; 
- Output is consistent with SCN-GAME-02 baselines.

</details>

---

<details id="tc_game05_015">
<summary><b>TC_GAME05_015 – Clicking a distant clue after zoom auto-centers correctly</b></summary>

**Test Scenario:** (SCN-GAME-05) 
Zoom & Focus  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Game loaded; 
Zoom 150%

**Test Steps:**  
1) Scroll to top-left. 
2) Click a Down clue near bottom-right (far off-screen initially).

**Test Data:**  


**Expected Result (ER):**  
- Grid scrolls to bring the start cell into view; 
- Caret is placed correctly; 
- Clue and word highlight match.

</details>

---

**Document version:** 1.0  
📅 **Last updated:** 2025-10-26  
✍️ **Author:** Pedro Henrique Li – QA Engineer
