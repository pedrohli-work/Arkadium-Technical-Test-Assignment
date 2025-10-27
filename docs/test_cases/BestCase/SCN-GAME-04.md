# Test Cases – SCN-GAME-04

**Scenario:** SCN-GAME-04  
**Prepared by:** Pedro Henrique Li (QA — Manual)  
**Language:** English (US)  

---

<details id="tc_game04_001">
<summary><b>TC_GAME04_001 – State: Idle → Running on first input</b></summary>

**Test Scenario:** (SCN-GAME-04) 
Timer  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Game loaded; 
Puzzle visible; 
Timer shows 00:00

**Test Steps:**  
1) Click inside any empty cell. 
2) Do not type; wait 3s. 
3) Type one letter.

**Test Data:**  


**Expected Result (ER):**  
- Timer remains 00:00 until the first character is entered; 
- Immediately after typing, timer starts incrementing from 00:00.

</details>

---

<details id="tc_game04_002">
<summary><b>TC_GAME04_002 – Pause/Resume via Settings modal</b></summary>

**Test Scenario:** (SCN-GAME-04) 
Timer  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Game loaded; 
Timer running (type at least one letter)

**Test Steps:**  
1) Open Settings (hamburger). 
2) Observe timer for 3s. 
3) Close Settings.

**Test Data:**  


**Expected Result (ER):**  
- Timer pauses (no increments) while Settings is open; 
- Upon closing, timer resumes from the pre-pause value (no jump).

</details>

---

<details id="tc_game04_003">
<summary><b>TC_GAME04_003 – Pause/Resume via Print modal</b></summary>

**Test Scenario:** (SCN-GAME-04) 
Timer  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Game loaded; 
Timer running

**Test Steps:**  
1) Open Print. 
2) Observe timer for 3s. 
3) Close Print.

**Test Data:**  


**Expected Result (ER):**  
- Timer pauses during Print modal; 
- Resumes on close with no time jump.

</details>

---

<details id="tc_game04_004">
<summary><b>TC_GAME04_004 – Pause/Resume via Leaderboard</b></summary>

**Test Scenario:** (SCN-GAME-04) 
Timer  
**Priority:** P1  
**Comments:** Use SHARED-LBD for deep behavior

**Pre-requisites:**  
Game loaded; 
Timer running

**Test Steps:**  
1) Open Leaderboard. 
2) Observe for 3s. 
3) Close Leaderboard.

**Test Data:**  


**Expected Result (ER):**  
- Timer pauses while Leaderboard is open; 
- Resumes immediately when closed.

</details>

---

<details id="tc_game04_005">
<summary><b>TC_GAME04_005 – Pause/Resume via Support modal</b></summary>

**Test Scenario:** (SCN-GAME-04) 
Timer  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Game loaded; 
Timer running

**Test Steps:**  
1) Open Support. 
2) Observe for 3s. 
3) Close Support.

**Test Data:**  


**Expected Result (ER):**  
- Timer pauses while Support is open; 
- Resumes when closed.

</details>

---

<details id="tc_game04_006">
<summary><b>TC_GAME04_006 – Tab blur/focus — pause behavior and drift check</b></summary>

**Test Scenario:** (SCN-GAME-04) 
Timer  
**Priority:** P1  
**Comments:** Document observed rule; record Δ

**Pre-requisites:**  
Game loaded; 
Timer running; 
Clock visible

**Test Steps:**  
1) Note current time (T0). 
2) Switch to another browser tab/window for 10s. 
3) Return to the game tab and observe time (T1).

**Test Data:**  


**Expected Result (ER):**  
- Document observed rule: expected behavior is no accumulation while unfocused (T1 ≈ T0). 
If time advanced, record drift and rule.

</details>

---

<details id="tc_game04_007">
<summary><b>TC_GAME04_007 – Minimize/restore window — pause behavior</b></summary>

**Test Scenario:** (SCN-GAME-04) 
Timer  
**Priority:** P1  
**Comments:** Document observed rule

**Pre-requisites:**  
Game loaded; 
Timer running

**Test Steps:**  
1) Note current time. 
2) Minimize window for 10s. 
3) Restore and observe timer.

**Test Data:**  


**Expected Result (ER):**  
- Document observed rule: expected behavior is paused while minimized; 
- If not, record advancement and rule.

</details>

---

<details id="tc_game04_008">
<summary><b>TC_GAME04_008 – Full Screen toggle — timer continuity</b></summary>

**Test Scenario:** (SCN-GAME-04) 
Timer  
**Priority:** P1  
**Comments:** Product-dependent; document if different

**Pre-requisites:**  
Game loaded; 
Timer running

**Test Steps:**  
1) Enter Full Screen via control. 
2) Wait 2s. 
3) Exit Full Screen (Esc).

**Test Data:**  


**Expected Result (ER):**  
- Timer continues running across Full Screen enter/exit; 
- No unintended pause or reset.

</details>

---

<details id="tc_game04_009">
<summary><b>TC_GAME04_009 – Zoom/resize — timer continuity and focus retention</b></summary>

**Test Scenario:** (SCN-GAME-04) 
Timer  
**Priority:** P1  
**Comments:** Zoom behavior detailed in SCN-GAME-05

**Pre-requisites:**  
Game loaded; 
Timer running; 
Active cell selected

**Test Steps:**  
1) Browser zoom to 125% then 150% then 100%. 
2) Resize window. 
3) Observe timer and caret.

**Test Data:**  


**Expected Result (ER):**  
- Timer keeps running; 
- Active cell remains in focus/editable; 
- No pause/reset due to zoom/resize.

</details>

---

<details id="tc_game04_010">
<summary><b>TC_GAME04_010 – Check/Reveal/Sound/Autocheck do not affect timer state</b></summary>

**Test Scenario:** (SCN-GAME-04) 
Timer  
**Priority:** P1  
**Comments:** Reveal effects on eligibility handled elsewhere

**Pre-requisites:**  
Game loaded; 
Timer running

**Test Steps:**  
1) Toggle Autocheck. 
2) Use Check letter/word/puzzle. 
3) Use Reveal letter/word. 4) Toggle Sound.

**Test Data:**  


**Expected Result (ER):**  
- Timer remains running and continuous; 
- None of these actions pause or reset the timer.

</details>

---

<details id="tc_game04_011">
<summary><b>TC_GAME04_011 – Completed state — timer stops and cannot resume</b></summary>

**Test Scenario:** (SCN-GAME-04) 
Timer  
**Priority:** P1  
**Comments:** Document any divergence

**Pre-requisites:**  
Game loaded; 
Solve puzzle to completion (no errors)

**Test Steps:**  
1) Observe transition to Completed. 
2) Attempt typing or opening/closing a modal.

**Test Data:**  


**Expected Result (ER):**  
- Timer stops at completion; 
- Further actions do not resume the timer; 
- Time remains fixed for the result.

</details>

---

<details id="tc_game04_012">
<summary><b>TC_GAME04_012 – Restart resets timer to 00:00 and returns to Idle</b></summary>

**Test Scenario:** (SCN-GAME-04) 
Timer  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Game loaded; 
Timer running

**Test Steps:**  
1) Open Settings. 
2) Choose Restart → Confirm. 
3) Observe timer and state.

**Test Data:**  


**Expected Result (ER):**  
- Timer resets to 00:00; 
- State returns to Idle (does not run until next input).

</details>

---

<details id="tc_game04_013">
<summary><b>TC_GAME04_013 – Exit to calendar — timer handling on return</b></summary>

**Test Scenario:** (SCN-GAME-04) 
Timer  
**Priority:** P1  
**Comments:** Deeper persistence in SCN-PERSIST-01

**Pre-requisites:**  
Game loaded; 
Timer running

**Test Steps:**  
1) Open Settings. 
2) Choose Exit. 
3) Re-enter the same day’s puzzle from landing.

**Test Data:**  


**Expected Result (ER):**  
- Document observed rule: timer persists or resets per product design; 
- Record which applies and whether a warning/prompt appeared.

</details>

---

<details id="tc_game04_014">
<summary><b>TC_GAME04_014 – Long pause via modal — elapsed exclusion check</b></summary>

**Test Scenario:** (SCN-GAME-04) 
Timer  
**Priority:** P1  
**Comments:** Allow ±1–2s measurement tolerance

**Pre-requisites:**  
Game loaded; 
Timer running

**Test Steps:**  
1) Open Settings and keep it open for 60s. 
2) Close Settings and observe timer jump.

**Test Data:**  


**Expected Result (ER):**  
- Timer excludes the paused interval (no 60s jump); 
- Total elapsed increases only while not paused.

</details>

---

<details id="tc_game04_015">
<summary><b>TC_GAME04_015 – Repeated blur/focus cycles — stability</b></summary>

**Test Scenario:** (SCN-GAME-04) 
Timer  
**Priority:** P1  
**Comments:** Log any deviations

**Pre-requisites:**  
Game loaded; 
Timer running

**Test Steps:**  
1) Perform 5 cycles: blur for 5s → refocus. 
2) Observe continuity and absence of drift accumulation.

**Test Data:**  


**Expected Result (ER):**  
- Timer behavior is consistent across cycles; 
- No cumulative drift or state corruption.

</details>

---

**Document version:** 1.0  
📅 **Last updated:** 2025-10-26  
✍️ **Author:** Pedro Henrique Li – QA Engineer
