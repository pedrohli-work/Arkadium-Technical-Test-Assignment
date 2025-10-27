# Test Cases – SCN-ACC-02

**Scenario:** SCN-ACC-02  
**Prepared by:** Pedro Henrique Li (QA — Manual)  
**Language:** English (US)  

---

<details id="tc_acc02_001">
<summary><b>TC_ACC02_001 – Open Delete Profile flow — entry point & warning</b></summary>

**Test Scenario:** (SCN-ACC-02) 
Profile Destructive  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Signed-in test account; 
My Profile page accessible

**Test Steps:**  
1) Navigate to My Profile. 
2) Click “Delete Profile”.

**Test Data:**  


**Expected Result (ER):**  
- Delete flow opens (modal or page); 
- Clear warning text is displayed; 
- Cancel/close is available.

</details>

---

<details id="tc_acc02_002">
<summary><b>TC_ACC02_002 – Cancel from Delete flow returns safely</b></summary>

**Test Scenario:** (SCN-ACC-02) 
Profile Destructive  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Delete confirmation visible

**Test Steps:**  
1) Click Cancel/Close (X/Esc).

**Test Data:**  


**Expected Result (ER):**  
- User is returned to My Profile; 
- No data loss; 
- Session remains active.

</details>

---

<details id="tc_acc02_003">
<summary><b>TC_ACC02_003 – Confirmation requirement (checkbox/typing confirm)</b></summary>

**Test Scenario:** (SCN-ACC-02) 
Profile Destructive  
**Priority:** P2  
**Comments:** Document exact mechanism (e.g., type “DELETE”)

**Pre-requisites:**  
Delete confirmation visible with confirm control

**Test Steps:**  
1) Attempt to confirm without ticking checkbox/typing phrase. 
2) Observe button state. 
3) Provide required confirmation and proceed (do not submit).

**Test Data:**  
Required phrase or checkbox

**Expected Result (ER):**  
- Confirm/Continue is disabled until requirement satisfied; 
- Once satisfied, it enables; 
- No premature deletion.

</details>

---

<details id="tc_acc02_004">
<summary><b>TC_ACC02_004 – Re-authentication requirement (if enforced)</b></summary>

**Test Scenario:** (SCN-ACC-02) 
Profile Destructive  
**Priority:** P2  
**Comments:** Document observed rule if no re-auth needed

**Pre-requisites:**  
Delete flow visible; password field shown (if product requires)

**Test Steps:**  
1) Enter wrong password. 
2) Submit. 
3) Enter correct password.

**Test Data:**  
Wrong vs correct account password

**Expected Result (ER):**  
- On wrong password, clear non-PII error; 
- No deletion occurs. On correct password, flow proceeds.

</details>

---

<details id="tc_acc02_005">
<summary><b>TC_ACC02_005 – 2FA challenge handling (if enabled)</b></summary>

**Test Scenario:** (SCN-ACC-02) 
Profile Destructive  
**Priority:** P3  
**Comments:** Optional; env-dependent

**Pre-requisites:**  
Account with 2FA enabled (if available)

**Test Steps:**  
1) Trigger deletion. 
2) Complete 2FA challenge.

**Test Data:**  


**Expected Result (ER):**  
- 2FA challenge is required and validated; 
- Failure cancels the action; 
- Success allows deletion to proceed.

</details>

---

<details id="tc_acc02_006">
<summary><b>TC_ACC02_006 – Successful deletion ends session and returns to public state</b></summary>

**Test Scenario:** (SCN-ACC-02) 
Profile Destructive  
**Priority:** P2  
**Comments:** Capture before/after screenshots

**Pre-requisites:**  
Delete flow ready to submit (all confirmations satisfied)

**Test Steps:**  
1) Confirm deletion. 
2) Observe redirect and header state.

**Test Data:**  


**Expected Result (ER):**  
- Account is deleted; 
- User is signed out; 
- Redirected to a public/landing page; 
- Header shows guest state; 
- Cannot access profile anymore.

</details>

---

<details id="tc_acc02_007">
<summary><b>TC_ACC02_007 – Post-deletion sign-in attempt with old credentials</b></summary>

**Test Scenario:** (SCN-ACC-02) 
Profile Destructive  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
TC_ACC02_006 completed

**Test Steps:**  
1) Open Sign-In. 
2) Enter deleted account email + old password.

**Test Data:**  


**Expected Result (ER):**  
- Sign-in fails with generic, non-PII error; 
- No recreation of the old session.

</details>

---

<details id="tc_acc02_008">
<summary><b>TC_ACC02_008 – Re-registration with the same email address</b></summary>

**Test Scenario:** (SCN-ACC-02) 
Profile Destructive  
**Priority:** P2  
**Comments:** Document observed retention policy

**Pre-requisites:**  
TC_ACC02_006 completed

**Test Steps:**  
1) Start Sign-Up with the same email. 
2) Complete sign-up steps.

**Test Data:**  
Deleted account email

**Expected Result (ER):**  
- Observed rule documented: email is reusable (new account created) 
or blocked per policy (e.g., temporary hold). No residual profile data is inherited.

</details>

---

<details id="tc_acc02_009">
<summary><b>TC_ACC02_009 – Data purging — Favorites cleared after deletion</b></summary>

**Test Scenario:** (SCN-ACC-02) 
Profile Destructive  
**Priority:** P2  
**Comments:** Seed a favorite before TC_ACC02_006

**Pre-requisites:**  
Account had at least one Favorite before deletion

**Test Steps:**  
1) After re-registration (if allowed), open Favorites.

**Test Data:**  


**Expected Result (ER):**  
- Favorites list is empty; 
- No legacy items from prior account remain.

</details>

---

<details id="tc_acc02_010">
<summary><b>TC_ACC02_010 – Data retention — Leaderboard history handling</b></summary>

**Test Scenario:** (SCN-ACC-02) 
Profile Destructive  
**Priority:** P2  
**Comments:** Document observed behavior

**Pre-requisites:**  
Account had a leaderboard entry prior to deletion

**Test Steps:**  
1) Open Leaderboard for the relevant day/period.

**Test Data:**  


**Expected Result (ER):**  
- Document observed rule: historic entries are removed, anonymized, 
or retained under prior display name without PII; 
- No broken rows.

</details>

---

<details id="tc_acc02_011">
<summary><b>TC_ACC02_011 – Purchases tab after deletion (access control)</b></summary>

**Test Scenario:** (SCN-ACC-02) 
Profile Destructive  
**Priority:** P2  
**Comments:** No real payment tests

**Pre-requisites:**  
TC_ACC02_006 completed

**Test Steps:**  
1) Attempt to access My Purchases via direct URL or nav.

**Test Data:**  


**Expected Result (ER):**  
- Access is blocked (guest-only state); 
- No exposure of prior purchase history; 
- Proper redirect or 401/403 handling.

</details>

---

<details id="tc_acc02_012">
<summary><b>TC_ACC02_012 – Newsletter/marketing preference revocation</b></summary>

**Test Scenario:** (SCN-ACC-02) 
Profile Destructive  
**Priority:** P3  
**Comments:** Optional; depends on mailing system

**Pre-requisites:**  
Delete flow initiated

**Test Steps:**  
1) Confirm deletion. 
2) (If system sends marketing) verify no further emails beyond compliance receipt.

**Test Data:**  


**Expected Result (ER):**  
- Marketing subscriptions are revoked; 
- Only a final transactional/compliance email may be sent.

</details>

---

<details id="tc_acc02_013">
<summary><b>TC_ACC02_013 – Grace period / undo capability (if implemented)</b></summary>

**Test Scenario:** (SCN-ACC-02) 
Profile Destructive  
**Priority:** P3  
**Comments:** Optional; product-dependent

**Pre-requisites:**  
Delete confirmation completed recently

**Test Steps:**  
1) Check for “undo”/restore link in confirmation email or UI. 
2) Attempt restore if present.

**Test Data:**  


**Expected Result (ER):**  
- Document observed rule: either no undo (hard delete) 
or time-bound restore available; 
- Restore succeeds within window or is refused after expiration.

</details>

---

<details id="tc_acc02_014">
<summary><b>TC_ACC02_014 – Multi-tab consistency — deletion in Tab A invalidates Tab B</b></summary>

**Test Scenario:** (SCN-ACC-02) 
Profile Destructive  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Profile open in two tabs

**Test Steps:**  
1) In Tab A, delete account. 
2) In Tab B, attempt a profile action (e.g., save username).

**Test Data:**  


**Expected Result (ER):**  
- Tab B actions fail gracefully (session invalid/expired); 
- Prompt to sign in; 
- No data leakage; 
- No JavaScript errors.

</details>

---

<details id="tc_acc02_015">
<summary><b>TC_ACC02_015 – Security & privacy hygiene throughout flow</b></summary>

**Test Scenario:** (SCN-ACC-02) 
Profile Destructive  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Signed-in; 
Observe network/URL/error toasts

**Test Steps:**  
1) Walk through deletion flow (until confirm stage). 
2) Inspect URLs and errors.

**Test Data:**  


**Expected Result (ER):**  
- No email/PII appears in URLs or error texts; 
- All steps over HTTPS; 
- Privacy/terms links available from the flow.

</details>

---

<details id="tc_acc02_016">
<summary><b>TC_ACC02_016 – Rate limiting / cooldown for repeated delete attempts</b></summary>

**Test Scenario:** (SCN-ACC-02) 
Profile Destructive  
**Priority:** P3  
**Comments:** Optional robustness check

**Pre-requisites:**  
Attempt to open/confirm delete rapidly

**Test Steps:**  
1) Trigger delete flow multiple times in quick succession.

**Test Data:**  


**Expected Result (ER):**  
- Flow remains stable; 
- If throttled, a graceful message shows; 
- No partial/duplicate deletion errors.

</details>

---

<details id="tc_acc02_017">
<summary><b>TC_ACC02_017 – Delete blocked when prerequisite conditions apply (if any)</b></summary>

**Test Scenario:** (SCN-ACC-02) 
Profile Destructive  
**Priority:** P3  
**Comments:** Optional; product-dependent

**Pre-requisites:**  
Account with any blocking prerequisites (e.g., open transactions)

**Test Steps:**  
1) Attempt deletion.

**Test Data:**  


**Expected Result (ER):**  
- Document observed rule: deletion may be blocked 
with clear messaging if prerequisites exist; 
- Otherwise proceed normally.

</details>

---

<details id="tc_acc02_018">
<summary><b>TC_ACC02_018 – Recaptcha or anti-abuse (if present)</b></summary>

**Test Scenario:** (SCN-ACC-02) 
Profile Destructive  
**Priority:** P3  
**Comments:** Optional; product-dependent

**Pre-requisites:**  
Flow displays CAPTCHA

**Test Steps:**  
1) Attempt deletion without solving CAPTCHA. 
2) Solve and retry.

**Test Data:**  


**Expected Result (ER):**  
- Deletion is blocked until CAPTCHA solved; 
- After solving, flow proceeds; f
- Failures show clear messages.

</details>

---

**Document version:** 1.0  
📅 **Last updated:** 2025-10-26  
✍️ **Author:** Pedro Henrique Li – QA Engineer
