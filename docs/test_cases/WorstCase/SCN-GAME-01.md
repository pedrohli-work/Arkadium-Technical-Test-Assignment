# 🎮 Test Cases – Guest Play End-to-End (SCN-GAME-01)

**Scenario:** SCN-GAME-01 – Guest Play End-to-End (Grid, Clues, Timer, Check/Autocheck, Reveal, Sound, Zoom)  
**Prepared by:** Pedro Henrique Li (QA — Manual)  
**Language:** English (US)  

---

<details id="tc_game01_001">
<summary><b>TC_GAME01_001 – Load puzzle as guest & HUD visible</b></summary>

**Test Scenario:** (SCN-GAME-01) Guest Play End-to-End  
**Priority:** P0  
**Comments:** Attach 2–3 screenshots

**Pre-requisites:**  
Open the SUT on desktop; Record browser/build, Resolution, Ad-blocker state; Audio ON; Guest state

**Test Steps:**  
1) On landing, click Play for today.
2) Wait for the game UI to render.

**Test Data:**  
N/A

**Expected Result:**  
- Puzzle view loads;
- Grid and clue panels visible;
- Header indicates guest;
- No overlays block HUD.

</details>

---

<details id="tc_game01_002">
<summary><b>TC_GAME01_002 – Keyboard accepts A–Z, rejects non-letters</b></summary>

**Test Scenario:** (SCN-GAME-01) Guest Play End-to-End  
**Priority:** P0  
**Comments:** —

**Pre-requisites:**  
TC_GAME01_001 executed; Caret in an editable cell

**Test Steps:**  
1) Type A, B, C.
2) Try typing “1” and “@”.

**Test Data:**  
A,B,C; “1”, “@”

**Expected Result:**  
- Letters are entered;
- Digits/symbols are ignored (no entry).

</details>

---

<details id="tc_game01_003">
<summary><b>TC_GAME01_003 – Arrow keys & Tab/Shift+Tab navigation</b></summary>

**Test Scenario:** (SCN-GAME-01) Guest Play End-to-End  
**Priority:** P0  
**Comments:** —

**Pre-requisites:**  
Puzzle open; A word selected

**Test Steps:**  
1) Press → repeatedly.
2) Press ←.
3) Press Tab (next clue) and Shift+Tab (previous).

**Test Data:**  
N/A

**Expected Result:**  
- Caret moves within the word;
- Tab selects the next clue;
- Shift+Tab the previous;
- Caret does not leave the grid area and focus remains in the grid.

</details>

---

<details id="tc_game01_004">
<summary><b>TC_GAME01_004 – Toggle Across/Down via keyboard (shortcut may vary)</b></summary>

**Test Scenario:** (SCN-GAME-01) Guest Play End-to-End  
**Priority:** P0  
**Comments:** If shortcut differs, adjust

**Pre-requisites:**  
Puzzle open; Active caret

**Test Steps:**  
Use the keyboard shortcut to toggle Across/Down

**Test Data:**  
N/A

**Expected Result:**  
- Orientation toggles;
- The clue header/indicator reflects the current mode.

</details>

---

<details id="tc_game01_005">
<summary><b>TC_GAME01_005 – Clue click moves caret & highlights active clue</b></summary>

**Test Scenario:** (SCN-GAME-01) Guest Play End-to-End  
**Priority:** P0  
**Comments:** —

**Pre-requisites:**  
Puzzle open

**Test Steps:**  
1) Click a clue in Across.
2) Click a clue in Down.

**Test Data:**  
N/A

**Expected Result:**  
- Caret moves to the correct start cell;
- Clicked clue becomes highlighted;
- Grid–clue sync maintained.

</details>

---

<details id="tc_game01_006">
<summary><b>TC_GAME01_006 – Timer starts on first input</b></summary>

**Test Scenario:** (SCN-GAME-01) Guest Play End-to-End  
**Priority:** P0  
**Comments:** —

**Pre-requisites:**  
Puzzle open; Timer at 00:00

**Test Steps:**  
1) Type the first character in any cell.

**Test Data:**  
N/A

**Expected Result:**  
- Timer changes from Idle to Running immediately after the first character.

</details>

---

<details id="tc_game01_007">
<summary><b>TC_GAME01_007 – Timer pauses in Settings modal; resumes on close</b></summary>

**Test Scenario:** (SCN-GAME-01) Guest Play End-to-End  
**Priority:** P0  
**Comments:** Short video recommended

**Pre-requisites:**  
Timer running

**Test Steps:**  
1) Open Settings (hamburger).
2) Observe timer.
3) Close the modal.

**Test Data:**  
N/A

**Expected Result:**  
- Timer pauses while the modal is open;
- Resumes on close;
- Elapsed time preserved.

</details>

---

<details id="tc_game01_008">
<summary><b>TC_GAME01_008 – Timer pauses in Leaderboard; resumes on close</b></summary>

**Test Scenario:** (SCN-GAME-01) Guest Play End-to-End  
**Priority:** P0  
**Comments:** Uses SHARED-LBD open/close

**Pre-requisites:**  
Timer running

**Test Steps:**  
1) Open Leaderboard (dock).
2) Wait ~3s.
3) Close it.

**Test Data:**  
N/A

**Expected Result:**  
- Timer remains paused while leaderboard is open;
- Resumes on close.

</details>

---

<details id="tc_game01_009">
<summary><b>TC_GAME01_009 – Backspace deletes & caret moves per rule</b></summary>

**Test Scenario:** (SCN-GAME-01) Guest Play End-to-End  
**Priority:** P0  
**Comments:** —

**Pre-requisites:**  
A word with ≥3 letters entered

**Test Steps:**  
1) Fill three cells.
2) Press Backspace twice.

**Test Data:**  
Letters A,B,C

**Expected Result:**  
- 1st backspace clears the 3rd cell and caret stays there;
- 2nd clears the 2nd and caret moves;
- Caret does not cross black cells.

</details>

---

<details id="tc_game01_010">
<summary><b>TC_GAME01_010 – Black cells are not editable</b></summary>

**Test Scenario:** (SCN-GAME-01) Guest Play End-to-End  
**Priority:** P0  
**Comments:** —

**Pre-requisites:**  
Grid visible

**Test Steps:**  
1) Attempt to focus/edit a black cell.

**Test Data:**  
N/A

**Expected Result:**  
- Black cells do not accept focus or input;
- Caret does not enter them.

</details>

---

<details id="tc_game01_011">
<summary><b>TC_GAME01_011 – Overwrite/advance behavior on typed letter</b></summary>

**Test Scenario:** (SCN-GAME-01) Guest Play End-to-End  
**Priority:** P0  
**Comments:** Record observed rule

**Pre-requisites:**  
A filled cell

**Test Steps:**  
1) Type over a filled cell.

**Test Data:**  
Letter “X”

**Expected Result:**  
- Observed behavior is overwrite (or skip/advance).
- The caret advances to the next cell according to the default product rule.

</details>

---

<details id="tc_game01_012">
<summary><b>TC_GAME01_012 – Check letter with Autocheck OFF</b></summary>

**Test Scenario:** (SCN-GAME-01) Guest Play End-to-End  
**Priority:** P0  
**Comments:** —

**Pre-requisites:**  
Autocheck OFF; An incorrect letter entered

**Test Steps:**  
1) Trigger Check letter.
2) Correct the letter.

**Test Data:**  
Wrong “X”; correct per clue

**Expected Result:**  
- Incorrect letter is flagged;
- After correction, the flag clears;
- No auto-flagging before Check.

</details>

---

<details id="tc_game01_013">
<summary><b>TC_GAME01_013 – Check word with Autocheck OFF</b></summary>

**Test Scenario:** (SCN-GAME-01) Guest Play End-to-End  
**Priority:** P0  
**Comments:** —

**Pre-requisites:**  
Autocheck OFF; Word contains one wrong letter

**Test Steps:**  
1) Trigger Check word.
2) Fix the wrong letter.

**Test Data:**  
One wrong letter

**Expected Result:**  
- The word errors are highlighted;
- Indicators clear upon correction.

</details>

---

<details id="tc_game01_014">
<summary><b>TC_GAME01_014 – Autocheck ON flags on entry & clears on fix</b></summary>

**Test Scenario:** (SCN-GAME-01) Guest Play End-to-End  
**Priority:** P0  
**Comments:** Parity with manual Check

**Pre-requisites:**  
Autocheck ON

**Test Steps:**  
1) Enter a wrong letter.
2) Replace with the correct letter.

**Test Data:**  
Wrong vs. correct

**Expected Result:**  
- Wrong entry is immediately flagged;
- On correction, the flag disappears without manual Check.

</details>

---

<details id="tc_game01_015">
<summary><b>TC_GAME01_015 – Reveal letter applies to active cell</b></summary>

**Test Scenario:** (SCN-GAME-01) Guest Play End-to-End  
**Priority:** P0  
**Comments:** —

**Pre-requisites:**  
Caret on a blank cell

**Test Steps:**  
1) Use Reveal letter.

**Test Data:**  
N/A

**Expected Result:**  
- Correct letter appears in that cell;
- UI marks as “revealed”;
- Leaderboard eligibility follows product rules.

</details>

---

<details id="tc_game01_016">
<summary><b>TC_GAME01_016 – Reveal word fills current word</b></summary>

**Test Scenario:** (SCN-GAME-01) Guest Play End-to-End  
**Priority:** P0  
**Comments:** —

**Pre-requisites:**  
A word selected

**Test Steps:**  
1) Use Reveal word.

**Test Data:**  
N/A

**Expected Result:**  
- All letters for the selected word appear;
- Consistent “revealed” marking applied.

</details>

---

<details id="tc_game01_017">
<summary><b>TC_GAME01_017 – Sound ON: single click/typing sound; no echo</b></summary>

**Test Scenario:** (SCN-GAME-01) Guest Play End-to-End  
**Priority:** P0  
**Comments:** —

**Pre-requisites:**  
Audio ON

**Test Steps:**  
1) Click toolbar buttons.
2) Type several letters.

**Test Data:**  
N/A

**Expected Result:**  
- Exactly one sound per action/keystroke;
- No overlap/echo artifacts.

</details>

---

<details id="tc_game01_018">
<summary><b>TC_GAME01_018 – Sound OFF mutes UI & typing; tab mute respected</b></summary>

**Test Scenario:** (SCN-GAME-01) Guest Play End-to-End  
**Priority:** P0  
**Comments:** —

**Pre-requisites:**  
As in TC_GAME01_017

**Test Steps:**  
1) Settings → Sound OFF.
2) Repeat prior actions.
3) Mute the browser tab.

**Test Data:**  
N/A

**Expected Result:**  
- No sounds with Sound OFF;
- Tab mute also silences;
- Toggling back to ON restores audio.

</details>

---

<details id="tc_game01_019">
<summary><b>TC_GAME01_019 – Zoom preserves focus & legibility</b></summary>

**Test Scenario:** (SCN-GAME-01) Guest Play End-to-End  
**Priority:** P0  
**Comments:** Short video useful

**Pre-requisites:**  
Caret on a cell; Zoom available

**Test Steps:**  
1) Select a cell.
2) Set zoom to 125% → 150% → 200%.
3) Type after each change.
4) Return to 100%.

**Test Data:**  
N/A

**Expected Result:**  
- Active cell remains visible/in focus;
- Letters are legible at all levels;
- Typing continues in the same cell/word.

</details>

---

<details id="tc_game01_020">
<summary><b>TC_GAME01_020 – Zoom does not break clue highlight sync</b></summary>

**Test Scenario:** (SCN-GAME-01) Guest Play End-to-End  
**Priority:** P0  
**Comments:** —

**Pre-requisites:**  
After TC_GAME01_019

**Test Steps:**  
1) Click a clue after changing zoom.

**Test Data:**  
N/A

**Expected Result:**  
- Active clue highlight matches the selected word;
- Caret placed at the correct start cell.

</details>

---

<details id="tc_game01_021">
<summary><b>TC_GAME01_021 – Footer strip shows date & author</b></summary>

**Test Scenario:** (SCN-GAME-01) Guest Play End-to-End  
**Priority:** P0  
**Comments:** Screenshot

**Pre-requisites:**  
Puzzle open

**Test Steps:**  
1) Observe the grid’s bottom strip.

**Test Data:**  
N/A

**Expected Result:**  
- Date and author of the puzzle are displayed correctly.

</details>

---

<details id="tc_game01_022">
<summary><b>TC_GAME01_022 – Complete puzzle → timer “Completed”</b></summary>

**Test Scenario:** (SCN-GAME-01) Guest Play End-to-End  
**Priority:** P0  
**Comments:** Note if a completion dialog appears

**Pre-requisites:**  
Puzzle nearly finished

**Test Steps:**  
1) Enter the remaining correct letters.

**Test Data:**  
Correct letters

**Expected Result:**  
- On completion with no errors: timer changes to Completed;
- End-state UI (message/state) reflects completion per product behavior.

</details>

---

**Document version:** 1.0  
📅 **Last updated:** 2025-10-26  
✍️ **Author:** Pedro Henrique Li – QA Engineer
