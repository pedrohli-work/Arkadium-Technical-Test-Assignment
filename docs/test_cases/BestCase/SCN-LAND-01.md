# Test Cases – SCN-LAND-01

**Scenario:** SCN-LAND-01  
**Prepared by:** Pedro Henrique Li (QA — Manual)  
**Language:** English (US)  

---

<details id="tc_land01_001">
<summary><b>TC_LAND01_001 – Landing loads: calendar visible, today highlighted, build/version present</b></summary>

**Test Scenario:** (SCN-LAND-01) 
Calendar & Counters  
**Priority:** P1  
**Comments:** Screenshot

**Pre-requisites:**  
Open SUT; 
Guest state; 
Record browser/build, resolution, ad-blocker state

**Test Steps:**  
1) Load landing. 
2) Observe calendar module.

**Test Data:**  


**Expected Result (ER):**  
- Calendar renders; 
- Today is visually highlighted; 
- Build/Version text is visible on the page.

</details>

---

<details id="tc_land01_002">
<summary><b>TC_LAND01_002 – Day carousel: Next/Previous arrows navigate</b></summary>

**Test Scenario:** (SCN-LAND-01) 
Calendar & Counters  
**Priority:** P1  
**Comments:** Note page/segment behavior

**Pre-requisites:**  
TC_LAND01_001

**Test Steps:**  
1) Click Next arrow. 
2) Click Previous arrow.

**Test Data:**  


**Expected Result (ER):**  
- Day carousel advances/rewinds by one page/segment; 
- Items shift correctly; 
- Highlight remains on the selected day.

</details>

---

<details id="tc_land01_003">
<summary><b>TC_LAND01_003 – Past day selectable and playable</b></summary>

**Test Scenario:** (SCN-LAND-01) 
Calendar & Counters  
**Priority:** P1  
**Comments:** 

**Pre-requisites:**  
Landing open

**Test Steps:**  
1) Select yesterday (or any past date). 
2) Observe CTA.

**Test Data:**  
Date = yesterday

**Expected Result (ER):**  
- Past date is selectable; 
- CTA shows Play or Play Again per product rule.

</details>

---

<details id="tc_land01_004">
<summary><b>TC_LAND01_004 – Future day unavailable</b></summary>

**Test Scenario:** (SCN-LAND-01) 
Calendar & Counters  
**Priority:** P1  
**Comments:** 

**Pre-requisites:**  
Landing open

**Test Steps:**  
1) Navigate to tomorrow (future date).

**Test Data:**  
Date = tomorrow

**Expected Result (ER):**  
- Future date is disabled (not selectable) or has no active Play CTA; 
- No navigation into unavailable puzzles.

</details>

---

<details id="tc_land01_005">
<summary><b>TC_LAND01_005 – Play (today) starts puzzle; return preserves selection</b></summary>

**Test Scenario:** (SCN-LAND-01) 
Calendar & Counters  
**Priority:** P1  
**Comments:** Capture both views

**Pre-requisites:**  
Landing open

**Test Steps:**  
1) Click Play on today. 
2) When game loads, use browser Back. 
3) Observe calendar state.

**Test Data:**  


**Expected Result (ER):**  
- Game view opens; 
- Using Back returns to landing with today still selected/highlighted; 
- Calendar state preserved.

</details>

---

<details id="tc_land01_006">
<summary><b>TC_LAND01_006 – Register indicator is an invitation only</b></summary>

**Test Scenario:** (SCN-LAND-01) 
Calendar & Counters  
**Priority:** P1  
**Comments:** 

**Pre-requisites:**  
Landing open

**Test Steps:**  
1) Identify days showing Register badge/indicator. 
2) Click Play on such a day as guest.

**Test Data:**  


**Expected Result (ER):**  
- Register appears only as an invitation; 
- Guest can Play without being forced to sign up.

</details>

---

<details id="tc_land01_007">
<summary><b>TC_LAND01_007 – Play Again resets puzzle state</b></summary>

**Test Scenario:** (SCN-LAND-01) 
Calendar & Counters  
**Priority:** P1  
**Comments:** Note if confirmation exists

**Pre-requisites:**  
A past/today puzzle partially filled (enter a few letters in-game, then return)

**Test Steps:**  
1) Return to landing. 
2) Click Play Again for that day. 
3) When game loads, inspect grid.

**Test Data:**  
A few letters typed earlier

**Expected Result (ER):**  
- Puzzle opens reset/fresh (per product rule), not containing previous entries; 
- If a confirmation dialog exists, it appears before reset.

</details>

---

<details id="tc_land01_008">
<summary><b>TC_LAND01_008 – Counters baseline captured</b></summary>

**Test Scenario:** (SCN-LAND-01) 
Calendar & Counters  
**Priority:** P1  
**Comments:** Put numbers in Comments

**Pre-requisites:**  
Landing open; 
Note current counters

**Test Steps:**  
1) Record Total Score and Puzzles Solved values.

**Test Data:**  
Baseline values

**Expected Result (ER):**  
- Baseline counters are captured for later comparison; 
- Numbers are legible and stable on refresh.

</details>

---

<details id="tc_land01_009">
<summary><b>TC_LAND01_009 – Puzzles Solved increments after a first-time completion</b></summary>

**Test Scenario:** (SCN-LAND-01) 
Calendar & Counters  
**Priority:** P1  
**Comments:** If already solved, pick another day

**Pre-requisites:**  
Baseline counters noted; 
Choose a previously unsolved day

**Test Steps:**  
1) Click Play for an unsolved day. 
2) Complete the puzzle (any valid method). 
3) Return to landing. 
4) Compare counters.

**Test Data:**  
Pick an unsolved day

**Expected Result (ER):**  
- Puzzles Solved increases by +1; 
- Total Score updates per product rule; 
- Values change immediately on landing.

</details>

---

<details id="tc_land01_010">
<summary><b>TC_LAND01_010 – Replays (Play Again) do not inflate solved count</b></summary>

**Test Scenario:** (SCN-LAND-01) 
Calendar & Counters  
**Priority:** P1  
**Comments:** Document rule observed

**Pre-requisites:**  
A day already solved once

**Test Steps:**  
1) Click Play Again for that solved day. 
2) Finish again. 
3) Check counters.

**Test Data:**  
Same day

**Expected Result (ER):**  
- Puzzles Solved follows product rule; 
- Record observed behavior in Comments.

</details>

---

<details id="tc_land01_011">
<summary><b>TC_LAND01_011 – Archive boundaries across carousel pages</b></summary>

**Test Scenario:** (SCN-LAND-01) 
Calendar & Counters  
**Priority:** P1  
**Comments:** 

**Pre-requisites:**  
Landing open

**Test Steps:**  
1) Use Previous to reach older pages. 
2) Use Next to return. 
3) Attempt to move beyond future boundary.

**Test Data:**  


**Expected Result (ER):**  
- Older archives remain reachable; 
- Next stops at the latest available set; 
- Controls disable/stop at boundary.

</details>

---

<details id="tc_land01_012">
<summary><b>TC_LAND01_012 – Build/Version visibility is stable across navigation</b></summary>

**Test Scenario:** (SCN-LAND-01) 
Calendar & Counters  
**Priority:** P2  
**Comments:** 

**Pre-requisites:**  
Build/version visible on landing

**Test Steps:**  
1) Note build/version. 
2) Navigate carousel several times. 
3) Reconfirm build/version.

**Test Data:**  


**Expected Result (ER):**  
- Build/version remains visible and unchanged while navigating days; 
- No flicker or disappearance.

</details>

---

<details id="tc_land01_013">
<summary><b>TC_LAND01_013 – Counters reflect completion without page reload</b></summary>

**Test Scenario:** (SCN-LAND-01) 
Calendar & Counters  
**Priority:** P1  
**Comments:** If reload is required, note as observation

**Pre-requisites:**  
A puzzle completed in the session

**Test Steps:**  
1) After completing a puzzle, return to landing. 
2) Observe counters immediately.

**Test Data:**  


**Expected Result (ER):**  
- Counters update without requiring manual page reload; 
- Values match expected increments.

</details>

---

<details id="tc_land01_014">
<summary><b>TC_LAND01_014 – Counters persistence after refresh (product-defined)</b></summary>

**Test Scenario:** (SCN-LAND-01) 
Calendar & Counters  
**Priority:** P2  
**Comments:** Note persistence rule

**Pre-requisites:**  
TC_LAND01_009 done; 
Landing showing updated counters

**Test Steps:**  
1) Refresh the page (F5/Ctrl+R). 
2) Observe counters.

**Test Data:**  


**Expected Result (ER):**  
- Counters persist across refresh if product supports persistence; 
- Otherwise, document observed behavior.

</details>

---

<details id="tc_land01_015">
<summary><b>TC_LAND01_015 – Today highlight remains correct after navigation</b></summary>

**Test Scenario:** (SCN-LAND-01) 
Calendar & Counters  
**Priority:** P2  
**Comments:** 

**Pre-requisites:**  
Landing open

**Test Steps:**  
1) Scroll away from today via carousel. 
2) Return to the segment containing today.

**Test Data:**  


**Expected Result (ER):**  
- The today tile returns with correct highlight; 
- No stale highlight on wrong day.

</details>

---

<details id="tc_land01_016">
<summary><b>TC_LAND01_016 – Return from game preserves calendar context</b></summary>

**Test Scenario:** (SCN-LAND-01) 
Calendar & Counters  
**Priority:** P2  
**Comments:** 

**Pre-requisites:**  
From landing, enter any day’s game, then return

**Test Steps:**  
1) Click Play for any day. 
2) In game, use browser Back. 
3) Observe selection/highlight.

**Test Data:**  
Any day

**Expected Result (ER):**  
- Returning to landing preserves the previously selected day and scroll position; 
- No jump to unrelated date.

</details>

---

**Document version:** 1.0  
📅 **Last updated:** 2025-10-26  
✍️ **Author:** Pedro Henrique Li – QA Engineer
