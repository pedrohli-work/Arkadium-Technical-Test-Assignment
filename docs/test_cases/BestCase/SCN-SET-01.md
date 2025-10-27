# Test Cases – SCN-SET-01

**Scenario:** SCN-SET-01  
**Prepared by:** Pedro Henrique Li (QA — Manual)  
**Language:** English (US)  

---

<details id="tc_set01_001">
<summary><b>TC_SET01_001 – Open Settings modal; options visible</b></summary>

**Test Scenario:** (SCN-SET-01) 
Settings & Controls  
**Priority:** P1  
**Comments:** Timer pause also covered in SCN-GAME-01

**Pre-requisites:**  
Game view loaded; 
Timer running

**Test Steps:**  
1) Click hamburger (Settings). 
2) Observe available options.

**Test Data:**  


**Expected Result (ER):**  
- Settings modal opens; 
- Timer pauses; 
- Options visible: Show timer, Arrow keys change direction, 
Skip over filled squares, 
Skip to next word, 
Increase clue size, 
Display clues as a list, 
Sound, 
Clues position, 
Puzzle info, 
Restart, 
Exit.

</details>

---

<details id="tc_set01_002">
<summary><b>TC_SET01_002 – Close Settings; timer resumes</b></summary>

**Test Scenario:** (SCN-SET-01) 
Settings & Controls  
**Priority:** P1  
**Comments:** 

**Pre-requisites:**  
TC_SET01_001

**Test Steps:**  
1) Close with X or Esc.

**Test Data:**  


**Expected Result (ER):**  
- Modal closes cleanly; 
- Timer resumes; 
- Puzzle state unchanged.

</details>

---

<details id="tc_set01_003">
<summary><b>TC_SET01_003 – Show timer toggle: ON→OFF→ON</b></summary>

**Test Scenario:** (SCN-SET-01) 
Settings & Controls  
**Priority:** P1  
**Comments:** 

**Pre-requisites:**  
Settings open; 
Timer visible

**Test Steps:**  
1) Toggle Show timer OFF. 
2) Close modal. 
3) Reopen Settings; toggle ON.

**Test Data:**  


**Expected Result (ER):**  
- Timer visibility hides on OFF and reappears on ON; 
- State persists between modal open/close.

</details>

---

<details id="tc_set01_004">
<summary><b>TC_SET01_004 – Arrow keys change direction</b></summary>

**Test Scenario:** (SCN-SET-01) 
Settings & Controls  
**Priority:** P1  
**Comments:** Record observed behavior

**Pre-requisites:**  
A word selected; 
Settings open

**Test Steps:**  
1) Enable “Arrow keys change direction”. 
2) Close modal. 
3) Press →/← and observe orientation switch vs move.

**Test Data:**  


**Expected Result (ER):**  
- With option enabled, arrow keys switch orientation (Across/Down) instead of only moving caret, per product rule.

</details>

---

<details id="tc_set01_005">
<summary><b>TC_SET01_005 – Skip over filled squares</b></summary>

**Test Scenario:** (SCN-SET-01) 
Settings & Controls  
**Priority:** P1  
**Comments:** 

**Pre-requisites:**  
Some letters filled in a word

**Test Steps:**  
1) Enable “Skip over filled squares”. 
2) Type letters across a partly filled word.

**Test Data:**  
Letters A/B/C

**Expected Result (ER):**  
- Caret skips cells that already have letters and advances to next empty cell.

</details>

---

<details id="tc_set01_006">
<summary><b>TC_SET01_006 – Skip to next word</b></summary>

**Test Scenario:** (SCN-SET-01) 
Settings & Controls  
**Priority:** P1  
**Comments:** 

**Pre-requisites:**  
End of a word reachable

**Test Steps:**  
1) Enable “Skip to next word”. 
2) Type to the end of the word.

**Test Data:**  


**Expected Result (ER):**  
- On completing the word, caret jumps to the next word automatically.

</details>

---

<details id="tc_set01_007">
<summary><b>TC_SET01_007 – Increase clue size</b></summary>

**Test Scenario:** (SCN-SET-01) 
Settings & Controls  
**Priority:** P1  
**Comments:** 

**Pre-requisites:**  
Clue panel visible

**Test Steps:**  
1) Enable “Increase clue size”. 
2) Observe clue text size.

**Test Data:**  


**Expected Result (ER):**  
- Clue text becomes larger/more readable; 
- No overlap or clipping.

</details>

---

<details id="tc_set01_008">
<summary><b>TC_SET01_008 – Display clues as a list</b></summary>

**Test Scenario:** (SCN-SET-01) 
Settings & Controls  
**Priority:** P1  
**Comments:** 

**Pre-requisites:**  
Default split panels active

**Test Steps:**  
1) Enable “Display clues as a list”. 
2) Observe clues layout.

**Test Data:**  


**Expected Result (ER):**  
- Across/Down are merged/reflowed into a single list; 
- Selection/highlight remains correct.

</details>

---

<details id="tc_set01_009">
<summary><b>TC_SET01_009 – Sound toggle (control level)</b></summary>

**Test Scenario:** (SCN-SET-01) 
Settings & Controls  
**Priority:** P1  
**Comments:** Deep audio checks in SCN-GAME-01

**Pre-requisites:**  
Audio ON

**Test Steps:**  
1) Disable Sound. 
2) Click toolbar buttons / type. 
3) Enable Sound.

**Test Data:**  


**Expected Result (ER):**  
- With Sound OFF: no UI/typing sounds. 
- With Sound ON: one sound per action; no echo/overlap.

</details>

---

<details id="tc_set01_010">
<summary><b>TC_SET01_010 – Clues position (e.g., Right of Grid)</b></summary>

**Test Scenario:** (SCN-SET-01) 
Settings & Controls  
**Priority:** P1  
**Comments:** If multiple positions exist, repeat

**Pre-requisites:**  
Grid + clues visible

**Test Steps:**  
1) Change Clues position to an available option. 
2) Close modal.

**Test Data:**  


**Expected Result (ER):**  
- Clue panel relocates accordingly; 
- Grid alignment stable; 
- No overlap; 
- Scroll works.

</details>

---

<details id="tc_set01_011">
<summary><b>TC_SET01_011 – Puzzle info opens; no side effects</b></summary>

**Test Scenario:** (SCN-SET-01) 
Settings & Controls  
**Priority:** P1  
**Comments:** 

**Pre-requisites:**  
Settings open

**Test Steps:**  
1) Click Puzzle info. 
2) Review details. 
3) Close.

**Test Data:**  


**Expected Result (ER):**  
- Info dialog opens with date/author/metadata; 
- Closing returns to Settings; 
- No changes to puzzle state.

</details>

---

<details id="tc_set01_012">
<summary><b>TC_SET01_012 – Toggles persist across modal reopen</b></summary>

**Test Scenario:** (SCN-SET-01) 
Settings & Controls  
**Priority:** P1  
**Comments:** 

**Pre-requisites:**  
At least one toggle changed

**Test Steps:**  
1) Close Settings. 
2) Reopen.

**Test Data:**  


**Expected Result (ER):**  
- Previously selected toggle states are retained within the session.

</details>

---

<details id="tc_set01_013">
<summary><b>TC_SET01_013 – Toggles persistence after page reload (product-defined)</b></summary>

**Test Scenario:** (SCN-SET-01) 
Settings & Controls  
**Priority:** P2  
**Comments:** Note the rule in Comments

**Pre-requisites:**  
At least one toggle changed; 
Record state

**Test Steps:**  
1) Reload page. 
2) Open Settings and verify states.

**Test Data:**  


**Expected Result (ER):**  
- Toggles persist across reload if supported; 
- Otherwise, document observed reset behavior.

</details>

---

<details id="tc_set01_014">
<summary><b>TC_SET01_014 – Restart (Cancel) keeps progress</b></summary>

**Test Scenario:** (SCN-SET-01) 
Settings & Controls  
**Priority:** P1  
**Comments:** 

**Pre-requisites:**  
Grid with some entries; 
Timer running

**Test Steps:**  
1) Open Settings → Restart. 
2) In confirmation, click Cancel.

**Test Data:**  
Few letters entered

**Expected Result (ER):**  
- Puzzle remains unchanged; 
- Timer and entries preserved.

</details>

---

<details id="tc_set01_015">
<summary><b>TC_SET01_015 – Restart (Confirm) resets grid & timer</b></summary>

**Test Scenario:** (SCN-SET-01) 
Settings & Controls  
**Priority:** P1  
**Comments:** Capture before/after

**Pre-requisites:**  
As above

**Test Steps:**  
1) Open Settings → Restart. 
2) Click Confirm.

**Test Data:**  


**Expected Result (ER):**  
- Grid cleared; 
- Timer reset to 00:00; 
- Settings/toggles retain their states.

</details>

---

<details id="tc_set01_016">
<summary><b>TC_SET01_016 – Exit returns to calendar</b></summary>

**Test Scenario:** (SCN-SET-01) 
Settings & Controls  
**Priority:** P1  
**Comments:** 

**Pre-requisites:**  
Any puzzle state

**Test Steps:**  
1) Open Settings → Exit.

**Test Data:**  


**Expected Result (ER):**  
- User is returned to calendar/landing view; 
- Selected day context is preserved per product rule.

</details>

---

<details id="tc_set01_017">
<summary><b>TC_SET01_017 – Footer info visible (More games, Credits, Build)</b></summary>

**Test Scenario:** (SCN-SET-01) 
Settings & Controls  
**Priority:** P2  
**Comments:** Use SHARED-LINKS to verify targets

**Pre-requisites:**  
In-game footer present

**Test Steps:**  
1) Scroll/observe in-game footer.

**Test Data:**  


**Expected Result (ER):**  
- More Arkadium games, Credits, and build/version are visible.

</details>

---

<details id="tc_set01_018">
<summary><b>TC_SET01_018 – External links from footer open safely</b></summary>

**Test Scenario:** (SCN-SET-01) 
Settings & Controls  
**Priority:** P2  
**Comments:** Execute detailed link checks via SHARED-LINKS

**Pre-requisites:**  
Footer visible; 
Pop-ups allowed

**Test Steps:**  
1) Click Credits (and/or More Arkadium games).

**Test Data:**  


**Expected Result (ER):**  
- Link opens in a new tab; 
- Current game/tab state is preserved; 
- No navigation loss.

</details>

---

**Document version:** 1.0  
📅 **Last updated:** 2025-10-26  
✍️ **Author:** Pedro Henrique Li – QA Engineer
