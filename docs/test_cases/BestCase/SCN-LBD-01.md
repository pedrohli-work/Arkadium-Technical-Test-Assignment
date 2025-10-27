# Test Cases – SCN-LBD-01

**Scenario:** SCN-LBD-01  
**Prepared by:** Pedro Henrique Li (QA — Manual)  
**Language:** English (US)  

---

<details id="tc_lbd01_001">
<summary><b>TC_LBD01_001 – Open/close Leaderboard; views and periods visible</b></summary>

**Test Scenario:** (SCN-LBD-01) 
Leaderboard  
**Priority:** P1  
**Comments:** Timer pause/resume covered in SCN-GAME-04

**Pre-requisites:**  
Game loaded (any day)

**Test Steps:**  
1) Open Leaderboard from the dock. 
2) Observe available views and periods. 
3) Close Leaderboard.

**Test Data:**  


**Expected Result (ER):**  
- Modal/panel opens and lists views “All Players” and “My Scores”; 
- Periods “Daily/Weekly/Monthly/All Time” are present; 
- Closing returns focus to the invoking control.

</details>

---

<details id="tc_lbd01_002">
<summary><b>TC_LBD01_002 – My Scores empty state (guest/new account)</b></summary>

**Test Scenario:** (SCN-LBD-01) 
Leaderboard  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Guest user or signed-in user with no submissions for the selected day

**Test Steps:**  
1) Open Leaderboard → “My Scores”.

**Test Data:**  


**Expected Result (ER):**  
- “My Scores” shows a clear empty state (no entries) with appropriate copy; 
- No errors.

</details>

---

<details id="tc_lbd01_003">
<summary><b>TC_LBD01_003 – Submit eligible time (no Reveal) → appears in My Scores</b></summary>

**Test Scenario:** (SCN-LBD-01) 
Leaderboard  
**Priority:** P1  
**Comments:** Document latency (e.g., ≤60s)

**Pre-requisites:**  
Game loaded; 
Signed-in OR guest if My Scores supports guests; 
Plan to finish without Reveal

**Test Steps:**  
1) Complete today’s puzzle without using Reveal. 
2) Open Leaderboard → “My Scores”. 
3) Refresh after up to the allowed latency.

**Test Data:**  


**Expected Result (ER):**  
- Today’s result appears in “My Scores” with correct time and date; 
- Appears within acceptable latency (document observed SLA).

</details>

---

<details id="tc_lbd01_004">
<summary><b>TC_LBD01_004 – Submission with Reveal → ineligible per product rule</b></summary>

**Test Scenario:** (SCN-LBD-01) 
Leaderboard  
**Priority:** P1  
**Comments:** Document observed rule

**Pre-requisites:**  
Game loaded; 
Plan to use Reveal at least once

**Test Steps:**  
1) Complete the puzzle using at least one Reveal. 
2) Open Leaderboard → “My Scores”.

**Test Data:**  


**Expected Result (ER):**  
- Document observed rule: entry is absent or marked ineligible; 
- No rank granted; messaging (if any) is coherent.

</details>

---

<details id="tc_lbd01_005">
<summary><b>TC_LBD01_005 – All Players list loads and shows ranks/times/population</b></summary>

**Test Scenario:** (SCN-LBD-01) 
Leaderboard  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Game loaded

**Test Steps:**  
1) Open Leaderboard → “All Players”.

**Test Data:**  


**Expected Result (ER):**  
- List shows ranks and times for the period/day in view; 
- At least one page of entries loads without error.

</details>

---

<details id="tc_lbd01_006">
<summary><b>TC_LBD01_006 – Sorting order — lower times rank higher</b></summary>

**Test Scenario:** (SCN-LBD-01) 
Leaderboard  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
All Players list has multiple varied times

**Test Steps:**  
1) Observe a sample of rows. 
2) Confirm ascending order by time (lower = better).

**Test Data:**  


**Expected Result (ER):**  
- Entries are ordered by best time ascending; 
- No inversions; 
- Ties handled consistently (see next case).

</details>

---

<details id="tc_lbd01_007">
<summary><b>TC_LBD01_007 – Tie-breaker rule for identical times</b></summary>

**Test Scenario:** (SCN-LBD-01) 
Leaderboard  
**Priority:** P1  
**Comments:** Document observed rule

**Pre-requisites:**  
Two or more entries with identical times present

**Test Steps:**  
1) Identify tied times. 
2) Observe displayed order.

**Test Data:**  


**Expected Result (ER):**  
- Document observed tie-breaker 
(e.g., earlier completion timestamp first, then alphabetical display name).

</details>

---

<details id="tc_lbd01_008">
<summary><b>TC_LBD01_008 – Period switch updates dataset</b></summary>

**Test Scenario:** (SCN-LBD-01) 
Leaderboard  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
All Players visible

**Test Steps:**  
1) Switch across Daily → Weekly → Monthly → All Time.

**Test Data:**  


**Expected Result (ER):**  
- List updates to the selected period; 
- Headers/labels match; 
- No stale data persists; 
- Rank/time formatting remains correct.

</details>

---

<details id="tc_lbd01_009">
<summary><b>TC_LBD01_009 – View switch: All Players ↔ My Scores</b></summary>

**Test Scenario:** (SCN-LBD-01) 
Leaderboard  
**Priority:** P1  
**Comments:** Document observed rule

**Pre-requisites:**  
Leaderboard open with data present

**Test Steps:**  
1) Toggle between “All Players” and “My Scores”.

**Test Data:**  


**Expected Result (ER):**  
- View content changes accordingly; 
- No cross-contamination of rows; 
- Previously selected period persists across the view switch (document rule if it resets).

</details>

---

<details id="tc_lbd01_010">
<summary><b>TC_LBD01_010 – Pagination / infinite scroll loads more entries</b></summary>

**Test Scenario:** (SCN-LBD-01) 
Leaderboard  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
All Players list supports more items than one page

**Test Steps:**  
1) Scroll to the bottom (or click “Load more”). 
2) Observe newly loaded items.

**Test Data:**  


**Expected Result (ER):**  
- Additional ranks load; 
- Order remains correct; 
- No duplicates; 
- Performance stays responsive.

</details>

---

<details id="tc_lbd01_011">
<summary><b>TC_LBD01_011 – Display name and privacy — no email/PII exposed</b></summary>

**Test Scenario:** (SCN-LBD-01) 
Leaderboard  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
List shows user-identifiable fields

**Test Steps:**  
1) Inspect displayed identity fields for your account and others.

**Test Data:**  


**Expected Result (ER):**  
- Display name or anonymized handle is shown; 
- Email or sensitive PII is never displayed.

</details>

---

<details id="tc_lbd01_012">
<summary><b>TC_LBD01_012 – Best-of-day logic on replay (improved time replaces)</b></summary>

**Test Scenario:** (SCN-LBD-01) 
Leaderboard  
**Priority:** P1  
**Comments:** Document observed rule if not best-of

**Pre-requisites:**  
Account with an existing eligible time for today

**Test Steps:**  
1) Replay today’s puzzle and achieve a better time. 
2) Open “My Scores”; check All Players rank.

**Test Data:**  


**Expected Result (ER):**  
- My Scores reflects the better time for today; 
- Rank in All Players improves accordingly; 
- Worse times do not replace the best-of-day.

</details>

---

<details id="tc_lbd01_013">
<summary><b>TC_LBD01_013 – Cross-session persistence (sign out/in)</b></summary>

**Test Scenario:** (SCN-LBD-01) 
Leaderboard  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Signed-in account with a recorded eligible time

**Test Steps:**  
1) Sign out. 
2) Sign back in. 
3) Open “My Scores” for the same day.

**Test Data:**  


**Expected Result (ER):**  
- Previously recorded time persists and is visible; 
- No loss of history due to sign-out.

</details>

---

<details id="tc_lbd01_014">
<summary><b>TC_LBD01_014 – Historic day leaderboard (archive navigation)</b></summary>

**Test Scenario:** (SCN-LBD-01) 
Leaderboard  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Landing allows selecting a previous day

**Test Steps:**  
1) From landing, open a previous day. 
2) Open Leaderboard for that day.

**Test Data:**  


**Expected Result (ER):**  
- Leaderboard shows entries for the chosen date; 
- My Scores reflects whether you had a submission on that date (often empty).

</details>

---

<details id="tc_lbd01_015">
<summary><b>TC_LBD01_015 – Time zone/date boundary correctness (today vs yesterday)</b></summary>

**Test Scenario:** (SCN-LBD-01) 
Leaderboard  
**Priority:** P1  
**Comments:** Document observed rule

**Pre-requisites:**  
Ability to complete near a day boundary

**Test Steps:**  
1) Complete a puzzle near a day boundary (or simulate by checking timestamps). 
2) Open Leaderboard for “today” and “yesterday”.

**Test Data:**  


**Expected Result (ER):**  
- Document observed rule: submission appears under the server’s date period; 
- No double counting across days.

</details>

---

<details id="tc_lbd01_016">
<summary><b>TC_LBD01_016 – Close behavior & focus return</b></summary>

**Test Scenario:** (SCN-LBD-01) 
Leaderboard  
**Priority:** P1  
**Comments:** Deep a11y in SCN-A11Y-01

**Pre-requisites:**  
Leaderboard open

**Test Steps:**  
1) Close Leaderboard via X, Esc, and outside click (if supported).

**Test Data:**  


**Expected Result (ER):**  
- Modal closes cleanly; 
- Keyboard focus returns to a logical control; 
- No lingering overlay blocks the game.

</details>

---

<details id="tc_lbd01_017">
<summary><b>TC_LBD01_017 – Error handling (graceful failure)</b></summary>

**Test Scenario:** (SCN-LBD-01) 
Leaderboard  
**Priority:** P2  
**Comments:** Optional; environment-dependent

**Pre-requisites:**  
Network throttling/devtools to simulate failure (if possible)

**Test Steps:**  
1) Open Leaderboard during a simulated load failure.

**Test Data:**  


**Expected Result (ER):**  
- An error/empty state is shown without crashing; 
- Closing the modal returns cleanly; the game remains usable.

</details>

---

**Document version:** 1.0  
📅 **Last updated:** 2025-10-26  
✍️ **Author:** Pedro Henrique Li – QA Engineer
