# Test Cases – SCN-GAME-03

**Scenario:** SCN-GAME-03  
**Prepared by:** Pedro Henrique Li (QA — Manual)  
**Language:** English (US)  

---

<details id="tc_game03_001">
<summary><b>TC_GAME03_001 – Autocheck OFF — Check letter flags a single wrong cell</b></summary>

**Test Scenario:** (SCN-GAME-03) 
Check×Autocheck  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Game loaded; 
Target word identified; 
Autocheck OFF

**Test Steps:**  
1) Select a cell of the target word. 
2) Type an incorrect letter. 
3) Use "Check letter". 
4) Replace with the correct letter.

**Test Data:**  
Wrong letter (e.g., "X"); correct letter per clue

**Expected Result (ER):**  
- The incorrect cell is marked as wrong after step 3; 
- After correction the mark clears; 
- No other cells are affected.

</details>

---

<details id="tc_game03_002">
<summary><b>TC_GAME03_002 – Autocheck OFF — Check word flags only wrong cells</b></summary>

**Test Scenario:** (SCN-GAME-03) 
Check×Autocheck  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Game loaded; 
Target word filled with one wrong letter; 
Autocheck OFF

**Test Steps:**  
1) Use "Check word". 
2) Correct the wrong letter.

**Test Data:**  
One wrong letter in word

**Expected Result (ER):**  
- Only the incorrect cell(s) in the selected word are marked; 
- After fixing, all marks for that word clear; 
- No effect on other words.

</details>

---

<details id="tc_game03_003">
<summary><b>TC_GAME03_003 – Autocheck OFF — Check puzzle shows all errors across grid</b></summary>

**Test Scenario:** (SCN-GAME-03) 
Check×Autocheck  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Game loaded; 
Multiple words with errors; 
Autocheck OFF

**Test Steps:**  
1) Use "Check puzzle". 
2) Fix one error. 
3) Use "Check puzzle" again.

**Test Data:**  
Mixed wrong entries across grid

**Expected Result (ER):**  
- All wrong cells in the grid are marked; 
- After fixing one, a subsequent Check puzzle shows remaining errors only; 
- Corrected cells are clear.

</details>

---

<details id="tc_game03_004">
<summary><b>TC_GAME03_004 – Autocheck ON — Immediate flag on wrong entry</b></summary>

**Test Scenario:** (SCN-GAME-03) 
Check×Autocheck  
**Priority:** P1  
**Comments:** Parity with manual Check

**Pre-requisites:**  
Game loaded; 
Autocheck ON

**Test Steps:**  
1) Select a cell. 
2) Type an incorrect letter. 
3) Type the correct letter.

**Test Data:**  
Wrong vs correct letter

**Expected Result (ER):**  
- Wrong entry is flagged immediately on input; 
- When replaced by the correct letter the flag disappears without manual Check.

</details>

---

<details id="tc_game03_005">
<summary><b>TC_GAME03_005 – Autocheck ON — Correct letters never flagged</b></summary>

**Test Scenario:** (SCN-GAME-03) 
Check×Autocheck  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Game loaded; 
Autocheck ON

**Test Steps:**  
1) Type the correct letters for a full word. 
2) Observe indicators.

**Test Data:**  
Correct letters for the word

**Expected Result (ER):**  
- No cells are flagged at any time; 
- Completion of the word shows no error indicators.

</details>

---

<details id="tc_game03_006">
<summary><b>TC_GAME03_006 – Mid-play toggle OFF→ON behavior on existing wrong input</b></summary>

**Test Scenario:** (SCN-GAME-03) 
Check×Autocheck  
**Priority:** P1  
**Comments:** Document observed rule

**Pre-requisites:**  
Game loaded; 
Autocheck OFF

**Test Steps:**  
1) Enter a wrong letter (no Check run). 
2) Toggle Autocheck ON. 
3) Observe indicators. 
4) Correct the letter.

**Test Data:**  
One wrong letter

**Expected Result (ER):**  
- Documented rule observed: either 
(a) existing wrong entries become flagged upon toggle ON, 
or (b) only future inputs are auto-checked; 
- In both cases, correcting clears the flag.

</details>

---

<details id="tc_game03_007">
<summary><b>TC_GAME03_007 – Consistency: Check word vs Autocheck ON for the same wrong pattern</b></summary>

**Test Scenario:** (SCN-GAME-03) 
Check×Autocheck  
**Priority:** P1  
**Comments:** Consistency oracle

**Pre-requisites:**  
Game loaded; 
Prepare one wrong letter in a word

**Test Steps:**  
1) With Autocheck OFF, run "Check word" and note marked cells. 
2) Undo. 
3) Toggle Autocheck ON and re-enter the same wrong letter.

**Test Data:**  
One wrong letter

**Expected Result (ER):**  
- Same set of cells is marked between manual 
Check word and Autocheck ON for the identical error pattern.

</details>

---

<details id="tc_game03_008">
<summary><b>TC_GAME03_008 – Multiple wrong letters — partial fixes update marks</b></summary>

**Test Scenario:** (SCN-GAME-03) 
Check×Autocheck  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Game loaded

**Test Steps:**  
1) Fill a word with 2–3 wrong letters. 
2) Use "Check word" (or Autocheck ON). 
3) Fix one wrong letter. 
4) Observe marks.

**Test Data:**  
Word with 2–3 wrong letters

**Expected Result (ER):**  
- All wrong cells are marked; 
- After fixing one, remaining wrong cells stay marked while the fixed cell clears.

</details>

---

<details id="tc_game03_009">
<summary><b>TC_GAME03_009 – Behavior with empty cells in a word</b></summary>

**Test Scenario:** (SCN-GAME-03) 
Check×Autocheck  
**Priority:** P1  
**Comments:** Document observed rule

**Pre-requisites:**  
Game loaded; 
Selected word contains empty cells

**Test Steps:**  
1) With Autocheck OFF, use "Check word". 
2) Observe marking for empties vs wrongs. 
3) Fill correctly and re-check.

**Test Data:**  
Word with empties + a wrong

**Expected Result (ER):**  
- Documented rule observed: empties are either treated as wrong 
and marked, or ignored until filled; 
- After correct completion, no marks remain.

</details>

---

<details id="tc_game03_010">
<summary><b>TC_GAME03_010 – Interaction with Revealed cells</b></summary>

**Test Scenario:** (SCN-GAME-03) 
Check×Autocheck  
**Priority:** P1  
**Comments:** Reveal should dominate style

**Pre-requisites:**  
Game loaded

**Test Steps:**  
1) Reveal a letter in a word. 
2) Enter a conflicting letter in the same cell (if allowed) or an adjacent wrong letter. 
3) Run "Check word" and observe.

**Test Data:**  
One revealed letter; adjacent wrong

**Expected Result (ER):**  
- Documented rule observed: revealed cells are not flagged 
as errors and retain reveal styling; 
- Error marks apply only to non-revealed incorrect cells.

</details>

---

<details id="tc_game03_011">
<summary><b>TC_GAME03_011 – Post-completion behavior (Completed state)</b></summary>

**Test Scenario:** (SCN-GAME-03) 
Check×Autocheck  
**Priority:** P1  
**Comments:** Document observed rule

**Pre-requisites:**  
Game loaded; 
Complete the puzzle (without errors)

**Test Steps:**  
1) After "Completed" state, attempt "Check letter/word/puzzle". 
2) Toggle Autocheck ON and type.

**Test Data:**  


**Expected Result (ER):**  
- Documented rule observed: Check actions are disabled or no-op after completion; 
- Autocheck does not introduce flags; 
- Leaderboard eligibility unaffected.

</details>

---

<details id="tc_game03_012">
<summary><b>TC_GAME03_012 – Backspace/overwrite clears error marks appropriately</b></summary>

**Test Scenario:** (SCN-GAME-03) 
Check×Autocheck  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Game loaded; 
One wrong cell is currently flagged

**Test Steps:**  
1) Press Backspace to clear the cell. 
2) Type the correct letter.

**Test Data:**  


**Expected Result (ER):**  
- Flag is removed when content is cleared; 
- After entering the correct letter, no error mark remains.

</details>

---

<details id="tc_game03_013">
<summary><b>TC_GAME03_013 – Scope — Check word does not mark other words</b></summary>

**Test Scenario:** (SCN-GAME-03) 
Check×Autocheck  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Game loaded; 
Two words with one wrong each

**Test Steps:**  
1) Select Word A and run "Check word". 
2) Observe Word B. 
3) Select Word B and run "Check word".

**Test Data:**  
Two words, each with one wrong

**Expected Result (ER):**  
- Check word only marks errors within the selected word; 
- Other words are unaffected until explicitly checked.

</details>

---

<details id="tc_game03_014">
<summary><b>TC_GAME03_014 – Restart clears all marks and resets checking state</b></summary>

**Test Scenario:** (SCN-GAME-03) 
Check×Autocheck  
**Priority:** P1  
**Comments:** Document default for Autocheck after restart

**Pre-requisites:**  
Game loaded; 
Some cells flagged via Check/Autocheck

**Test Steps:**  
1) Open Settings. 
2) Choose "Restart" → Confirm. 
3) Observe grid indicators.

**Test Data:**  


**Expected Result (ER):**  
- All entered letters and error marks are cleared; 
- Autocheck returns to default state per product rule; 
- Timer resets.

</details>

---

**Document version:** 1.0  
📅 **Last updated:** 2025-10-26  
✍️ **Author:** Pedro Henrique Li – QA Engineer
