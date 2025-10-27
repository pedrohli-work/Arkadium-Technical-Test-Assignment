# Test Cases – SCN-A11Y-01

**Scenario:** SCN-A11Y-01  
**Prepared by:** Pedro Henrique Li (QA — Manual)  
**Language:** English (US)  

---

<details id="tc_a11y01_001">
<summary><b>TC_A11Y01_001 – Global focus order: header → main → dock → footer</b></summary>

**Test Scenario:** (SCN-A11Y-01) 
Keyboard Only  
**Priority:** P1/NFR  
**Comments:** —

**Pre-requisites:**  
Landing page loaded; 
Mouse untouched

**Test Steps:**  
1) Press Tab repeatedly from top of page to end. 
2) Use Shift+Tab to reverse.

**Test Data:**  


**Expected Result (ER):**  
- Focus moves in a logical order: 
header controls → main content (calendar/CTA) → dock controls → footer links; 
- Reverse order works; 
- No unexpected jumps.

</details>

---

<details id="tc_a11y01_002">
<summary><b>TC_A11Y01_002 – Visible focus indicator on all interactive elements</b></summary>

**Test Scenario:** (SCN-A11Y-01) 
Keyboard Only  
**Priority:** P1/NFR  
**Comments:** —

**Pre-requisites:**  
Landing page loaded

**Test Steps:**  
1) Tab through navbar links, CTAs, chips, dock buttons, and footer links.

**Test Data:**  


**Expected Result (ER):**  
- Every interactive element shows a clear visible 
focus style (outline/highlight) meeting contrast requirements; 
- Focus never becomes invisible.

</details>

---

<details id="tc_a11y01_003">
<summary><b>TC_A11Y01_003 – Navigate day carousel and start Play (no mouse)</b></summary>

**Test Scenario:** (SCN-A11Y-01) 
Keyboard Only  
**Priority:** P1/NFR  
**Comments:** —

**Pre-requisites:**  
Landing page loaded

**Test Steps:**  
1) Tab to “Previous/Next day” arrows; activate with Enter/Space. 
2) Tab to Play; press Enter.

**Test Data:**  


**Expected Result (ER):**  
- Day changes using keyboard only; 
- Play starts the game; 
- No pointer required.

</details>

---

<details id="tc_a11y01_004">
<summary><b>TC_A11Y01_004 – Open/close Settings modal from keyboard</b></summary>

**Test Scenario:** (SCN-A11Y-01) 
Keyboard Only  
**Priority:** P1/NFR  
**Comments:** —

**Pre-requisites:**  
Game loaded as guest

**Test Steps:**  
1) Tab to the game menu button; press Enter to open. 
2) Press Esc to close. 
3) Reopen, then Tab to Close (X) and hit Space.

**Test Data:**  


**Expected Result (ER):**  
- Modal opens; 
- Page behind is inert; 
- Esc and Close (X) both close the modal; 
- Focus returns to the invoking button.

</details>

---

<details id="tc_a11y01_005">
<summary><b>TC_A11Y01_005 – Settings controls are operable with Tab/Space</b></summary>

**Test Scenario:** (SCN-A11Y-01) 
Keyboard Only  
**Priority:** P1/NFR  
**Comments:** —

**Pre-requisites:**  
Game loaded; 
Settings open

**Test Steps:**  
1) Use Tab/Shift+Tab to reach toggles/sliders. 
2) Toggle with Space/Enter. 
3) Use arrow keys where applicable (e.g., sliders).

**Test Data:**  


**Expected Result (ER):**  
- All controls (checkboxes/toggles/sliders) can be reached and changed via keyboard; 
- Changes apply immediately; 
- No trap.

</details>

---

<details id="tc_a11y01_006">
<summary><b>TC_A11Y01_006 – Grid entry and navigation via keyboard only</b></summary>

**Test Scenario:** (SCN-A11Y-01) 
Keyboard Only  
**Priority:** P1/NFR  
**Comments:** —

**Pre-requisites:**  
Game loaded; 
Cursor in grid

**Test Steps:**  
1) Type letters A–Z. 
2) Use arrow keys to move. 
3) Use Tab/Shift+Tab to move word focus.

**Test Data:**  


**Expected Result (ER):**  
- Letters input works; 
- Arrow keys move caret predictably; 
- Tab cycles words; 
- Focus stays in grid; 
- No mouse required.

</details>

---

<details id="tc_a11y01_007">
<summary><b>TC_A11Y01_007 – Toggle Across/Down orientation from keyboard</b></summary>

**Test Scenario:** (SCN-A11Y-01) 
Keyboard Only  
**Priority:** P1/NFR  
**Comments:** If shortcut differs, document in Comments

**Pre-requisites:**  
Game loaded; 
A word active

**Test Steps:**  
1) Use product shortcut (e.g., Space) to toggle orientation. 
2) Confirm caret moves to correct start position.

**Test Data:**  


**Expected Result (ER):**  
- Orientation toggles via keyboard; 
- Highlight/caret update correctly; 
- No reliance on mouse click.

</details>

---

<details id="tc_a11y01_008">
<summary><b>TC_A11Y01_008 – Toolbar actions (Check/Reveal/Print) by keyboard</b></summary>

**Test Scenario:** (SCN-A11Y-01) 
Keyboard Only  
**Priority:** P1/NFR  
**Comments:** —

**Pre-requisites:**  
Game loaded

**Test Steps:**  
1) Tab to Check menu; open with Enter; arrow to option; Enter to select. 
2) Repeat for Reveal. 
3) Tab to Print and open.

**Test Data:**  


**Expected Result (ER):**  
- Menus open and options are selectable with keyboard only; 
- Chosen actions execute; 
- Focus remains contained in the modal when open.

</details>

---

<details id="tc_a11y01_009">
<summary><b>TC_A11Y01_009 – Print modal keyboard traversal & close</b></summary>

**Test Scenario:** (SCN-A11Y-01) 
Keyboard Only  
**Priority:** P1/NFR  
**Comments:** —

**Pre-requisites:**  
Print modal open

**Test Steps:**  
1) Tab through all options (mode, layout, font, slider). 
2) Activate “Build PDF” with Enter. 
3) Close with Esc.

**Test Data:**  


**Expected Result (ER):**  
- All controls reachable; 
- Build can be activated; 
- Esc (and Close) dismisses modal; 
- Focus returns to Print button.

</details>

---

<details id="tc_a11y01_010">
<summary><b>TC_A11Y01_010 – Leaderboard open/close and tab order</b></summary>

**Test Scenario:** (SCN-A11Y-01) 
Keyboard Only  
**Priority:** P1/NFR  
**Comments:** —

**Pre-requisites:**  
Leaderboard available

**Test Steps:**  
1) Open Leaderboard from dock with Enter. 
2) Tab through tabs (“All Players”/“My Scores”) and period filters. 
3) Close with Esc.

**Test Data:**  


**Expected Result (ER):**  
- All controls reachable; 
- Selection changes via keyboard; 
- Esc closes; 
- Focus returns to dock trigger.

</details>

---

<details id="tc_a11y01_011">
<summary><b>TC_A11Y01_011 – Support modal keyboard traversal</b></summary>

**Test Scenario:** (SCN-A11Y-01) 
Keyboard Only  
**Priority:** P1/NFR  
**Comments:** —

**Pre-requisites:**  
Support available

**Test Steps:**  
1) Open Support from dock with Enter. 
2) Tab through options (chat/contact/FAQ/WhatsApp). 
3) Close with Esc.

**Test Data:**  


**Expected Result (ER):**  
- All Support options are reachable and actionable; 
- Modal closes via Esc; 
- Focus returns to Support button.

</details>

---

<details id="tc_a11y01_012">
<summary><b>TC_A11Y01_012 – Full Screen toggle via keyboard & Esc to exit</b></summary>

**Test Scenario:** (SCN-A11Y-01) 
Keyboard Only  
**Priority:** P1/NFR  
**Comments:** —

**Pre-requisites:**  
Game loaded

**Test Steps:**  
1) Tab to Full Screen; press Enter. 
2) Verify Esc exits.

**Test Data:**  


**Expected Result (ER):**  
- Full Screen can be entered with keyboard; 
- Esc exits reliably; 
- Focus remains on a logical element post-exit.

</details>

---

<details id="tc_a11y01_013">
<summary><b>TC_A11Y01_013 – Auth modal (Sign In) keyboard-only flow</b></summary>

**Test Scenario:** (SCN-A11Y-01) 
Keyboard Only  
**Priority:** P1/NFR  
**Comments:** No need to complete login here

**Pre-requisites:**  
Auth modal opened from header

**Test Steps:**  
1) Tab to email; type. 
2) Tab to password; type. 
3) Tab to “Continue”; Enter. 
4) Tab to “Forgot password”; Enter.

**Test Data:**  


**Expected Result (ER):**  
- All fields/links are operable via keyboard; 
- Focus order is logical; 
- Visible focus always present; 
- Esc closes and returns focus to header.

</details>

---

<details id="tc_a11y01_014">
<summary><b>TC_A11Y01_014 – Sign-Up consent checkboxes reachable & operable</b></summary>

**Test Scenario:** (SCN-A11Y-01) 
Keyboard Only  
**Priority:** P1/NFR  
**Comments:** —

**Pre-requisites:**  
Sign-Up step visible

**Test Steps:**  
1) Tab to required/optional checkboxes. 
2) Toggle with Space. 
3) Activate Privacy/Terms links with Enter.

**Test Data:**  


**Expected Result (ER):**  
- Checkboxes toggle from keyboard; 
- Links open without losing modal state; 
- Focus restoration works on return.

</details>

---

<details id="tc_a11y01_015">
<summary><b>TC_A11Y01_015 – No keyboard trap in ad iframes (when visible)</b></summary>

**Test Scenario:** (SCN-A11Y-01) 
Keyboard Only  
**Priority:** P1/NFR  
**Comments:** Deep ad tests in SCN-ADS-02

**Pre-requisites:**  
Ad frame visible (post-whitelist)

**Test Steps:**  
1) Tab around ad area. 
2) Ensure Tab can leave the ad to game controls.

**Test Data:**  


**Expected Result (ER):**  
- Focus may enter the ad controls but is not trapped; 
- User can continue to game UI; 
- Closing the ad returns focus to a logical control.

</details>

---

<details id="tc_a11y01_016">
<summary><b>TC_A11Y01_016 – Footer links reachable and open via Enter/Footer return</b></summary>

**Test Scenario:** (SCN-A11Y-01) 
Keyboard Only  
**Priority:** P1/NFR  
**Comments:** —

**Pre-requisites:**  
Footer visible

**Test Steps:**  
1) Tab to several footer links. 
2) Open with Enter. 
3) Return to original tab and continue Tab order.

**Test Data:**  


**Expected Result (ER):**  
- Footer links are keyboard-operable; 
- Landing/game state preserved; 
- Tab order continues logically after return.

</details>

---

<details id="tc_a11y01_017">
<summary><b>TC_A11Y01_017 – Focus return after closing any modal (consistency)</b></summary>

**Test Scenario:** (SCN-A11Y-01) 
Keyboard Only  
**Priority:** P1/NFR  
**Comments:** —

**Pre-requisites:**  
Any in-site modal open

**Test Steps:**  
1) Open a modal (Settings/Print/Leaderboard/Support). 
2) Close with Esc or Close (X).

**Test Data:**  


**Expected Result (ER):**  
- On close, focus returns to the element that opened the modal (or a logical fallback); 
- No focus loss to body/document.

</details>

---

<details id="tc_a11y01_018">
<summary><b>TC_A11Y01_018 – Error message visibility (inline/live region)</b></summary>

**Test Scenario:** (SCN-A11Y-01) 
Keyboard Only  
**Priority:** P1/NFR  
**Comments:** Announcement optional to document

**Pre-requisites:**  
Trigger a simple validation error (e.g., empty email)

**Test Steps:**  
1) With keyboard, submit an empty/invalid field. 
2) Do not use mouse.

**Test Data:**  


**Expected Result (ER):**  
- Error message becomes visible and is placed next to the field; 
- Focus moves to the field or error summary; 
- (if ARIA-live exists) message is announced—document observed behavior.

</details>

---

<details id="tc_a11y01_019">
<summary><b>TC_A11Y01_019 – Skip-to-content (if implemented) works with keyboard</b></summary>

**Test Scenario:** (SCN-A11Y-01) 
Keyboard Only  
**Priority:** P2/NFR  
**Comments:** Optional; product-dependent

**Pre-requisites:**  
Page top

**Test Steps:**  
1) Press Tab once to see if a “Skip to content” link appears. 
2) Activate it.

**Test Data:**  


**Expected Result (ER):**  
- If present, skip link becomes visible and moves focus to main content; 
- If not present, document as not implemented (not a failure for this scope).

</details>

---

<details id="tc_a11y01_020">
<summary><b>TC_A11Y01_020 – No unintended page scroll on key actions</b></summary>

**Test Scenario:** (SCN-A11Y-01) 
Keyboard Only  
**Priority:** P1/NFR  
**Comments:** —

**Pre-requisites:**  
Game loaded; 
Any modal open

**Test Steps:**  
1) While a modal is open, press PageUp/PageDown/Space.

**Test Data:**  


**Expected Result (ER):**  
- Page behind the modal does not scroll; 
- Background remains inert; 
- Only modal content scrolls if overflowed.

</details>

---

**Document version:** 1.0  
📅 **Last updated:** 2025-10-26  
✍️ **Author:** Pedro Henrique Li – QA Engineer
