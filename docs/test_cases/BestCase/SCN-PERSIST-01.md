# Test Cases – SCN-PERSIST-01

**Scenario:** SCN-PERSIST-01  
**Prepared by:** Pedro Henrique Li (QA — Manual)  
**Language:** English (US)  

---

<details id="tc_persist01_001">
<summary><b>TC_PERSIST01_001 – Guest — reload preserves or resets progress (document rule)</b></summary>

**Test Scenario:** (SCN-PERSIST-01) 
Persistence  
**Priority:** P2  
**Comments:** Document both grid and timer rules

**Pre-requisites:**  
Game loaded as guest; 
Start filling a few cells

**Test Steps:**  
1) Enter 5–10 letters across multiple words. 
2) Reload the page (Ctrl/Cmd+R). 
3) Re-open the same day’s puzzle.

**Test Data:**  


**Expected Result (ER):**  
- Document observed rule: either (a) entries persist after reload, 
or (b) grid resets for guests. Timer behavior documented (persist vs reset).

</details>

---

<details id="tc_persist01_002">
<summary><b>TC_PERSIST01_002 – Signed-in — reload preserves progress and timer (if designed)</b></summary>

**Test Scenario:** (SCN-PERSIST-01) 
Persistence  
**Priority:** P2  
**Comments:** Record observed timer policy

**Pre-requisites:**  
Signed-in user; 
Puzzle partially filled

**Test Steps:**  
1) Enter letters; let timer run ≥10s. 
2) Reload. 
3) Re-open puzzle.

**Test Data:**  


**Expected Result (ER):**  
- Puzzle entries persist; 
- Timer persists or resets per product rule; 
- No data loss; 
- No duplication of entries.

</details>

---

<details id="tc_persist01_003">
<summary><b>TC_PERSIST01_003 – Exit to calendar and return — state maintained</b></summary>

**Test Scenario:** (SCN-PERSIST-01) 
Persistence  
**Priority:** P2  
**Comments:** Exit behavior also covered in SCN-SET-01

**Pre-requisites:**  
Puzzle partially filled

**Test Steps:**  
1) Open in-game menu → Exit. 
2) From landing, click Play for the same day.

**Test Data:**  


**Expected Result (ER):**  
- Entries and timer persist or reset per product rule; 
- Landing counters unaffected until completion; 
- No prompts lost.

</details>

---

<details id="tc_persist01_004">
<summary><b>TC_PERSIST01_004 – Close browser tab/window and reopen via URL</b></summary>

**Test Scenario:** (SCN-PERSIST-01) 
Persistence  
**Priority:** P2  
**Comments:** Note session TTL if sign-in expires

**Pre-requisites:**  
Puzzle partially filled

**Test Steps:**  
1) Close tab/window. 
2) Reopen SUT via bookmark/URL. 
3) Re-enter the same day.

**Test Data:**  


**Expected Result (ER):**  
- State persists per rule (guest vs signed-in); 
- No requirement to re-auth if remember-me/session valid.

</details>

---

<details id="tc_persist01_005">
<summary><b>TC_PERSIST01_005 – Autocheck/Settings toggles persistence after reload</b></summary>

**Test Scenario:** (SCN-PERSIST-01) 
Persistence  
**Priority:** P2  
**Comments:** Document which toggles persist

**Pre-requisites:**  
Toggles changed from defaults

**Test Steps:**  
1) Toggle Autocheck, Sound, Show timer, etc. 
2) Reload. 
3) Verify states.

**Test Data:**  


**Expected Result (ER):**  
- Toggles persist for the session or reset to defaults per product rule; 
- Changes are stable across one reload.

</details>

---

<details id="tc_persist01_006">
<summary><b>TC_PERSIST01_006 – Across browser tabs — no conflict and latest wins (document rule)</b></summary>

**Test Scenario:** (SCN-PERSIST-01) 
Persistence  
**Priority:** P2  
**Comments:** Record conflict resolution behavior

**Pre-requisites:**  
Puzzle open in Tab A (with edits), open same day in Tab B

**Test Steps:**  
1) Type letters in Tab A. 
2) Switch to Tab B and type different letters in the same cells. 
3) Reload one tab.

**Test Data:**  


**Expected Result (ER):**  
- Document observed rule: last writer wins, or per-tab isolation until reload; 
- No corruption; 
- No JS errors.

</details>

---

<details id="tc_persist01_007">
<summary><b>TC_PERSIST01_007 – Device/browser change — signed-in continuity</b></summary>

**Test Scenario:** (SCN-PERSIST-01) 
Persistence  
**Priority:** P2  
**Comments:** Env permitting; else mark N/A

**Pre-requisites:**  
Signed-in on Browser A with partial progress

**Test Steps:**  
1) On Browser B (or profile), sign in. 
2) Open the same day’s puzzle.

**Test Data:**  


**Expected Result (ER):**  
- Document observed rule: progress syncs via server 
(visible on B) or is device-local only; 
- Timer rule documented; 
- No stale cache causing mismatch.

</details>

---

<details id="tc_persist01_008">
<summary><b>TC_PERSIST01_008 – Guest → Sign-in mid-progress — migration of state</b></summary>

**Test Scenario:** (SCN-PERSIST-01) 
Persistence  
**Priority:** P2  
**Comments:** Note if modal closes and state remains

**Pre-requisites:**  
Game open as guest with partial entries

**Test Steps:**  
1) Open Sign-In and authenticate. 
2) Return to puzzle.

**Test Data:**  


**Expected Result (ER):**  
- Document observed rule: entries migrate to the signed-in profile (persist), 
or a fresh state is created; 
- No loss/crash; timer rule documented.

</details>

---

<details id="tc_persist01_009">
<summary><b>TC_PERSIST01_009 – Restart clears persisted state (grid and timer)</b></summary>

**Test Scenario:** (SCN-PERSIST-01) 
Persistence  
**Priority:** P2  
**Comments:** Also validates clear-on-restart durability

**Pre-requisites:**  
Puzzle partially filled

**Test Steps:**  
1) Use Restart → Confirm. 
2) Reload and re-open same day.

**Test Data:**  


**Expected Result (ER):**  
- Grid is empty; 
- Prior persisted entries are cleared; 
- Timer at 00:00; 
- Settings return to defaults per rule.

</details>

---

<details id="tc_persist01_010">
<summary><b>TC_PERSIST01_010 – Reveal effects and eligibility flags persist</b></summary>

**Test Scenario:** (SCN-PERSIST-01) 
Persistence  
**Priority:** P2  
**Comments:** Eligibility cross-check with SCN-LBD-01

**Pre-requisites:**  
At least one Reveal applied

**Test Steps:**  
1) Apply Reveal letter/word. 
2) Reload and re-open.

**Test Data:**  


**Expected Result (ER):**  
- Reveal markers (and any eligibility impact) persist per rule; 
- UI styling consistent post-reload.

</details>

---

<details id="tc_persist01_011">
<summary><b>TC_PERSIST01_011 – Completion — results persist and counters update</b></summary>

**Test Scenario:** (SCN-PERSIST-01) 
Persistence  
**Priority:** P2  
**Comments:** Record counter update latency if any

**Pre-requisites:**  
Puzzle completed today

**Test Steps:**  
1) Finish puzzle. 
2) Reload landing. 
3) Re-open the day’s puzzle.

**Test Data:**  


**Expected Result (ER):**  
- Completion state and time persist (if designed); 
- Landing counters update (Total Score, Puzzles Solved) and persist after reload.

</details>

---

<details id="tc_persist01_012">
<summary><b>TC_PERSIST01_012 – Archive navigation does not overwrite current day’s state</b></summary>

**Test Scenario:** (SCN-PERSIST-01) 
Persistence  
**Priority:** P2  
**Comments:** Day scoping oracle

**Pre-requisites:**  
One day partially filled; 
Switch to another day

**Test Steps:**  
1) Exit to calendar. 
2) Open a previous day then return to today.

**Test Data:**  


**Expected Result (ER):**  
- State for each day remains isolated; 
- No leakage of entries between dates; 
- Today’s progress intact.

</details>

---

<details id="tc_persist01_013">
<summary><b>TC_PERSIST01_013 – Clear site data/cookies — expected loss of local state</b></summary>

**Test Scenario:** (SCN-PERSIST-01) 
Persistence  
**Priority:** P2  
**Comments:** Do not run on accounts you need preserved

**Pre-requisites:**  
Know how to clear storage in browser

**Test Steps:**  
1) Partially fill puzzle (guest). 
2) Clear cookies/site data for domain. 
3) Reload and re-open puzzle.

**Test Data:**  


**Expected Result (ER):**  
- Local state is lost as expected; 
- Product shows fresh puzzle; 
- Signed-in session may end; 
- Behavior documented.

</details>

---

<details id="tc_persist01_014">
<summary><b>TC_PERSIST01_014 – Offline/Network loss mid-play — resilience (if possible)</b></summary>

**Test Scenario:** (SCN-PERSIST-01) 
Persistence  
**Priority:** P3  
**Comments:** Optional; env dependent

**Pre-requisites:**  
DevTools offline or disable network

**Test Steps:**  
1) Start puzzle. 
2) Go offline. 
3) Make edits. 
4) Go online, reload.

**Test Data:**  


**Expected Result (ER):**  
- Document observed rule: offline edits are kept locally (if supported) or lost; 
- On reconnect, app recovers gracefully without crash.

</details>

---

<details id="tc_persist01_015">
<summary><b>TC_PERSIST01_015 – Session timeout/expiry — graceful re-auth (signed-in)</b></summary>

**Test Scenario:** (SCN-PERSIST-01) 
Persistence  
**Priority:** P3  
**Comments:** Optional; depends on TTL visibility

**Pre-requisites:**  
Signed-in; 
Idle until session possibly expires

**Test Steps:**  
1) Idle or simulate expiry. 
2) Attempt to continue/edit. 
3) Reload and sign in again.

**Test Data:**  


**Expected Result (ER):**  
- Document observed rule: prompt to re-auth without 
data loss if persisted server-side; 
- Clean handling of expired session.

</details>

---

<details id="tc_persist01_016">
<summary><b>TC_PERSIST01_016 – Persistence of UI preferences (clue list, clue size) after reload</b></summary>

**Test Scenario:** (SCN-PERSIST-01) 
Persistence  
**Priority:** P2  
**Comments:** Document observed preference persistence

**Pre-requisites:**  
User changed “Display clues as a list” and “Increase clue size”

**Test Steps:**  
1) Toggle those settings. 
2) Reload and re-open puzzle.

**Test Data:**  


**Expected Result (ER):**  
- Preference persists or resets per product rule; 
- Visual presentation matches saved choice; 
- No duplication of lists.

</details>

---

**Document version:** 1.0  
📅 **Last updated:** 2025-10-26  
✍️ **Author:** Pedro Henrique Li – QA Engineer
