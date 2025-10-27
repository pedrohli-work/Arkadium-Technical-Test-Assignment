# Test Cases – SCN-ACC-01

**Scenario:** SCN-ACC-01  
**Prepared by:** Pedro Henrique Li (QA — Manual)  
**Language:** English (US)  

---

<details id="tc_acc01_001">
<summary><b>TC_ACC01_001 – Open My Profile and verify sections render</b></summary>

**Test Scenario:** (SCN-ACC-01) 
Profile/Favorites/Purchases/Plus  
**Priority:** P2  
**Comments:** Screenshot

**Pre-requisites:**  
Signed in; 
Landing loaded

**Test Steps:**  
1) Open account menu → My Profile.

**Test Data:**  


**Expected Result (ER):**  
- Profile page opens; 
- Sections visible: Avatar, Username, Birthday (date picker), 
Country (dropdown), Email (read-only), 
Newsletter preferences, Password update, Delete profile.

</details>

---

<details id="tc_acc01_002">
<summary><b>TC_ACC01_002 – Email is read-only</b></summary>

**Test Scenario:** (SCN-ACC-01) 
Profile  
**Priority:** P2  
**Comments:** 

**Pre-requisites:**  
Profile visible

**Test Steps:**  
1) Attempt to edit email field.

**Test Data:**  


**Expected Result (ER):**  
- Email field cannot be edited (disabled or non-editable control).

</details>

---

<details id="tc_acc01_003">
<summary><b>TC_ACC01_003 – Edit Username (inline/pencil) saves and persists</b></summary>

**Test Scenario:** (SCN-ACC-01) 
Profile  
**Priority:** P2  
**Comments:** Note constraints if any

**Pre-requisites:**  
Profile visible; 
Username editable

**Test Steps:**  
1) Click edit (pencil). 
2) Change username. 
3) Save. 
4) Refresh page.

**Test Data:**  
e.g., QA_User_01

**Expected Result (ER):**  
- Username updates immediately and persists after refresh; 
- No unintended logout.

</details>

---

<details id="tc_acc01_004">
<summary><b>TC_ACC01_004 – Birthday via date picker accepts valid date</b></summary>

**Test Scenario:** (SCN-ACC-01) 
Profile  
**Priority:** P2  
**Comments:** Document actual format (DD/MM/YYYY vs MM/DD/YYYY)

**Pre-requisites:**  
Profile visible

**Test Steps:**  
1) Open date picker. 
2) Select a valid past date. 
3) Save (if applicable).

**Test Data:**  
e.g., 1990-05-10

**Expected Result (ER):**  
- Birthday shows selected date in the expected format; 
- Value persists on refresh.

</details>

---

<details id="tc_acc01_005">
<summary><b>TC_ACC01_005 – Birthday rejects invalid/future date</b></summary>

**Test Scenario:** (SCN-ACC-01) 
Profile  
**Priority:** P2  
**Comments:** Product-dependent

**Pre-requisites:**  
Profile visible

**Test Steps:**  
1) Attempt to set future date.

**Test Data:**  
e.g., next month

**Expected Result (ER):**  
- Control prevents selection or shows clear validation error; 
- Value not saved.

</details>

---

<details id="tc_acc01_006">
<summary><b>TC_ACC01_006 – Country selection saves and persists</b></summary>

**Test Scenario:** (SCN-ACC-01) 
Profile  
**Priority:** P2  
**Comments:** 

**Pre-requisites:**  
Profile visible

**Test Steps:**  
1) Open Country dropdown. 
2) Select a country. 
3) Save. 
4) Refresh.

**Test Data:**  
e.g., Brazil

**Expected Result (ER):**  
- Country updates and persists after refresh.

</details>

---

<details id="tc_acc01_007">
<summary><b>TC_ACC01_007 – Newsletter toggle on/off persists</b></summary>

**Test Scenario:** (SCN-ACC-01) 
Profile  
**Priority:** P2  
**Comments:** 

**Pre-requisites:**  
Profile visible

**Test Steps:**  
1) Toggle Announcements and special offers ON. 
2) Refresh. 
3) Toggle OFF. 
4) Refresh.

**Test Data:**  


**Expected Result (ER):**  
- Toggle state changes immediately and persists across refresh.

</details>

---

<details id="tc_acc01_008">
<summary><b>TC_ACC01_008 – Password update: rules enforced & success path</b></summary>

**Test Scenario:** (SCN-ACC-01) 
Profile  
**Priority:** P2  
**Comments:** Match sign-up rules

**Pre-requisites:**  
Profile visible

**Test Steps:**  
1) Enter Current PW. 
2) Enter New PW (<8 chars or no uppercase) → observe. 
3) Enter valid New PW + Confirm match. 
4) Submit.

**Test Data:**  
Current: valid; 
New invalid: abc123; 
New valid: NewPassWord9

**Expected Result (ER):**  
- Submit disabled until rules pass; 
- With valid inputs, update succeeds; 
- Success messaging shown; 
- Session remains valid.

</details>

---

<details id="tc_acc01_009">
<summary><b>TC_ACC01_009 – Password update: wrong current or mismatch</b></summary>

**Test Scenario:** (SCN-ACC-01) 
Profile  
**Priority:** P2  
**Comments:** Capture exact messages

**Pre-requisites:**  
Profile visible

**Test Steps:**  
1) Enter wrong current PW + valid new + mismatch confirm. 
2) Submit.

**Test Data:**  
Wrong current; Confirm ≠ New

**Expected Result (ER):**  
- Clear error for wrong current; 
- Mismatch error shown; 
- Password not changed; 
- Fields remain editable.

</details>

---

<details id="tc_acc01_010">
<summary><b>TC_ACC01_010 – reCAPTCHA appears (if required)</b></summary>

**Test Scenario:** (SCN-ACC-01) 
Profile  
**Priority:** P2  
**Comments:** Product-dependent

**Pre-requisites:**  
Profile → Password block

**Test Steps:**  
1) Trigger the password update flow where CAPTCHA is expected.

**Test Data:**  


**Expected Result (ER):**  
- reCAPTCHA renders and validates; 
- Submission blocked until solved; 
- Success after solving.

</details>

---

<details id="tc_acc01_011">
<summary><b>TC_ACC01_011 – Delete profile: cancel path</b></summary>

**Test Scenario:** (SCN-ACC-01) 
Profile  
**Priority:** P2  
**Comments:** 

**Pre-requisites:**  
Profile visible

**Test Steps:**  
1) Click Delete profile. 
2) In confirmation, click Cancel.

**Test Data:**  


**Expected Result (ER):**  
- Account is not deleted; 
- User remains signed in; 
- Profile intact.

</details>

---

<details id="tc_acc01_012">
<summary><b>TC_ACC01_012 – Delete profile: confirm path</b></summary>

**Test Scenario:** (SCN-ACC-01) 
Profile  
**Priority:** P2  
**Comments:** Use disposable account only

**Pre-requisites:**  
Test account only

**Test Steps:**  
1) Click Delete profile. 
2) Confirm deletion.

**Test Data:**  


**Expected Result (ER):**  
- Account is deleted; 
- Session ends; 
- User returned to guest state/landing; 
- Re-sign-in fails for deleted account.

</details>

---

<details id="tc_acc01_013">
<summary><b>TC_ACC01_013 – Favorites empty state</b></summary>

**Test Scenario:** (SCN-ACC-01) 
Favorites  
**Priority:** P2  
**Comments:** Screenshot

**Pre-requisites:**  
Signed in; 
No favorites

**Test Steps:**  
1) Open Favorites.

**Test Data:**  


**Expected Result (ER):**  
- Empty state shown: message like “You don’t have any favorites yet” + CTA “Find your next favorite!”.

</details>

---

<details id="tc_acc01_014">
<summary><b>TC_ACC01_014 – Add/remove favorite from game reflects in Favorites</b></summary>

**Test Scenario:** (SCN-ACC-01) 
Favorites  
**Priority:** P2  
**Comments:** Sync timing may require refresh

**Pre-requisites:**  
Signed in

**Test Steps:**  
1) Open a game. 
2) Click Favorite (♥) ON. 
3) Go to Favorites. 
4) Remove from list. 
5) Return to game.

**Test Data:**  


**Expected Result (ER):**  
- Game is listed in Favorites; 
- Removing in Favorites reflects back in game (icon OFF) after refresh/reopen.

</details>

---

<details id="tc_acc01_015">
<summary><b>TC_ACC01_015 – My Purchases empty state</b></summary>

**Test Scenario:** (SCN-ACC-01) 
Purchases  
**Priority:** P2  
**Comments:** 

**Pre-requisites:**  
Signed in; 
No purchases

**Test Steps:**  
1) Open My Purchases.

**Test Data:**  


**Expected Result (ER):**  
- Empty state displayed: “You don’t have any purchases yet.” + Buy Gems CTA.

</details>

---

<details id="tc_acc01_016">
<summary><b>TC_ACC01_016 – Buy Gems CTA opens store safely</b></summary>

**Test Scenario:** (SCN-ACC-01) 
Purchases  
**Priority:** P2  
**Comments:** Do not complete payment

**Pre-requisites:**  
My Purchases visible

**Test Steps:**  
1) Click Buy Gems.

**Test Data:**  


**Expected Result (ER):**  
- Store/checkout page opens in new tab or same tab per product rule; 
- Current session remains stable.

</details>

---

<details id="tc_acc01_017">
<summary><b>TC_ACC01_017 – Plans and benefits render correctly</b></summary>

**Test Scenario:** (SCN-ACC-01) 
Arkadium Plus  
**Priority:** P2  
**Comments:** Screenshot

**Pre-requisites:**  
Signed in

**Test Steps:**  
1) Open Arkadium Plus section.

**Test Data:**  


**Expected Result (ER):**  
- Plans displayed (e.g., Annual, Monthly) with benefits (trial, no disruptive ads, subscriber games, gems, VIP support); 
- Pricing visible.

</details>

---

<details id="tc_acc01_018">
<summary><b>TC_ACC01_018 – Subscribe CTAs open subscription flow</b></summary>

**Test Scenario:** (SCN-ACC-01) 
Arkadium Plus  
**Priority:** P2  
**Comments:** Do not submit payment

**Pre-requisites:**  
Plus section visible

**Test Steps:**  
1) Click Subscribe and Save (Annual). 
2) Click Subscribe (Monthly).

**Test Data:**  


**Expected Result (ER):**  
- Each CTA launches the correct subscription/checkout flow in a stable way; 
- No crash; modal/page loads.

</details>

---

<details id="tc_acc01_019">
<summary><b>TC_ACC01_019 – Session persistence after profile edits</b></summary>

**Test Scenario:** (SCN-ACC-01) 
Cross-area  
**Priority:** P2  
**Comments:** 

**Pre-requisites:**  
After any profile change

**Test Steps:**  
1) Refresh page. 
2) Navigate to game and back.

**Test Data:**  


**Expected Result (ER):**  
- User remains signed in; 
- Updated profile fields remain applied; 
- No regression to old values.

</details>

---

<details id="tc_acc01_020">
<summary><b>TC_ACC01_020 – Keyboard traversal within Profile</b></summary>

**Test Scenario:** (SCN-ACC-01) 
A11y/Usability (light)  
**Priority:** P2  
**Comments:** Deep A11y lives in SHARED-A11Y

**Pre-requisites:**  
Profile visible

**Test Steps:**  
1) Use Tab/Shift+Tab across controls. 
2) Activate primary actions via Enter/Space.

**Test Data:**  


**Expected Result (ER):**  
- Focus order is logical; 
- Controls reachable; 
- Toggles and buttons operable by keyboard; 
- No trap.

</details>

---

<details id="tc_acc01_021">
<summary><b>TC_ACC01_021 – Avatar upload/crop/save (optional)</b></summary>

**Test Scenario:** (SCN-ACC-01) 
Avatar  
**Priority:** P3  
**Comments:** Only if feature exists

**Pre-requisites:**  
Profile shows avatar edit

**Test Steps:**  
1) Click avatar edit. 
2) Upload image. 
3) Crop/save. 
4) Refresh.

**Test Data:**  
Small PNG/JPG

**Expected Result (ER):**  
- Avatar updates and persists; 
- file type/size validated; 
- Graceful error on invalid file.

</details>

---

**Document version:** 1.0  
📅 **Last updated:** 2025-10-26  
✍️ **Author:** Pedro Henrique Li – QA Engineer
