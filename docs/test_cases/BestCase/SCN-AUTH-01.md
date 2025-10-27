# Test Cases – SCN-AUTH-01

**Scenario:** SCN-AUTH-01  
**Prepared by:** Pedro Henrique Li (QA — Manual)  
**Language:** English (US)  
 
---

<details id="tc_auth01_001">
<summary><b>TC_AUTH01_001 – Open Sign Up modal from header</b></summary>

**Test Scenario:** (SCN-AUTH-01) 
Email Sign-Up  
**Priority:** P2  
**Comments:** 

**Pre-requisites:**  
Landing loaded; guest state

**Test Steps:**  
1) Click Sign in (or “Sign In or Sign Up”).

**Test Data:**  


**Expected Result (ER):**  
- Authentication modal opens on Step 1; 
- Page behind remains visible; 
- Focus moves into modal.

</details>

---

<details id="tc_auth01_002">
<summary><b>TC_AUTH01_002 – Close modal (X/Esc/outside) returns focus</b></summary>

**Test Scenario:** (SCN-AUTH-01) 
Email Sign-Up  
**Priority:** P2  
**Comments:** A11y: focus return

**Pre-requisites:**  
Modal open (Step 1)

**Test Steps:**  
1) Close via X. 
2) Reopen. 
3) Close via Esc. 
4) Reopen. 
5) Click outside modal.

**Test Data:**  


**Expected Result (ER):**  
- Modal closes cleanly in all methods; 
- Focus returns to the trigger; 
- User remains guest.

</details>

---

<details id="tc_auth01_003">
<summary><b>TC_AUTH01_003 – Step 1: valid email enables Continue</b></summary>

**Test Scenario:** (SCN-AUTH-01) 
Email Sign-Up  
**Priority:** P2  
**Comments:** Record normalization observed

**Pre-requisites:**  
Modal open (Step 1)

**Test Steps:**  
1) Enter a valid email. 
2) Observe Continue state. 
3) Click Continue.

**Test Data:**  
test.user+qa@example.com

**Expected Result (ER):**  
- Email is normalized (trim/case as applicable); 
- Continue enables; 
- Proceed to Step 2.

</details>

---

<details id="tc_auth01_004">
<summary><b>TC_AUTH01_004 – Step 1: invalid email blocks Continue with inline error</b></summary>

**Test Scenario:** (SCN-AUTH-01) 
Email Sign-Up  
**Priority:** P2  
**Comments:** List exact messages

**Pre-requisites:**  
Modal open (Step 1)

**Test Steps:**  
1) Enter invalid formats (missing @, double @@, trailing dot). 
2) Observe validation.

**Test Data:**  
userexample.com, user@@ex.com, u@ex.

**Expected Result (ER):**  
- Inline error shown; 
- Continue remains disabled; 
- No navigation to Step 2.

</details>

---

<details id="tc_auth01_005">
<summary><b>TC_AUTH01_005 – Step 1: disposable domain handling</b></summary>

**Test Scenario:** (SCN-AUTH-01) 
Email Sign-Up  
**Priority:** P2  
**Comments:** Product-dependent

**Pre-requisites:**  
Modal open (Step 1)

**Test Steps:**  
1) Enter a disposable domain (if restricted). 
2) Observe validation.

**Test Data:**  
user@mailinator.com

**Expected Result (ER):**  
- If blocked, a clear error is shown and Continue disabled; 
- Otherwise document “allowed”.

</details>

---

<details id="tc_auth01_006">
<summary><b>TC_AUTH01_006 – Step 1: existing email routes to Sign-In</b></summary>

**Test Scenario:** (SCN-AUTH-01) 
Email Sign-Up  
**Priority:** P2  
**Comments:** Covered also in SCN-AUTH-02

**Pre-requisites:**  
Modal open (Step 1)

**Test Steps:**  
1) Enter a known existing email. 
2) Click Continue.

**Test Data:**  
Existing account email

**Expected Result (ER):**  
- User is routed to Sign-In / Welcome back (password screen), not to Step 2.

</details>

---

<details id="tc_auth01_007">
<summary><b>TC_AUTH01_007 – Step 1: Privacy links open safely</b></summary>

**Test Scenario:** (SCN-AUTH-01) 
Email Sign-Up  
**Priority:** P2  
**Comments:** Use SHARED-LINKS for deep checks

**Pre-requisites:**  
Modal open (Step 1)

**Test Steps:**  
1) Click Privacy Policy / Player Agreement.

**Test Data:**  


**Expected Result (ER):**  
- Links open in a new tab; 
- Modal remains open and unchanged.

</details>

---

<details id="tc_auth01_008">
<summary><b>TC_AUTH01_008 – Step 2 shows selected email</b></summary>

**Test Scenario:** (SCN-AUTH-01) 
Email Sign-Up  
**Priority:** P2  
**Comments:** 

**Pre-requisites:**  
On Step 2 from TC_AUTH01_003

**Test Steps:**  
1) Observe the email shown at the top.

**Test Data:**  
The email from Step 1

**Expected Result (ER):**  
- “You are signing up with …” shows the exact email entered in Step 1.

</details>

---

<details id="tc_auth01_009">
<summary><b>TC_AUTH01_009 – Password rules gate Continue</b></summary>

**Test Scenario:** (SCN-AUTH-01) 
Email Sign-Up  
**Priority:** P2  
**Comments:** Capture rule indicators

**Pre-requisites:**  
On Step 2

**Test Steps:**  
1) Enter <8 chars (no uppercase). 
2) Enter 8+ chars, no uppercase. 
3) Enter 8+ with uppercase. 
4) Click Continue on valid.

**Test Data:**  
abc123, abcdefgh, Abcdefgh1

**Expected Result (ER):**  
- Visual rule indicators update per input; 
- Continue only enables when min 8 and ≥1 uppercase are satisfied; 
- Proceeds to Step 3.

</details>

---

<details id="tc_auth01_010">
<summary><b>TC_AUTH01_010 – Password show/hide does not reset field</b></summary>

**Test Scenario:** (SCN-AUTH-01) 
Email Sign-Up  
**Priority:** P2  
**Comments:** 

**Pre-requisites:**  
On Step 2 with a value typed

**Test Steps:**  
1) Toggle show/hide. 
2) Observe content.

**Test Data:**  
Abcdefgh1

**Expected Result (ER):**  
- Toggling reveals/obscures the same value; 
- Field not cleared; caret preserved.

</details>

---

<details id="tc_auth01_011">
<summary><b>TC_AUTH01_011 – Consents: marketing optional; policies mandatory</b></summary>

**Test Scenario:** (SCN-AUTH-01) 
Email Sign-Up  
**Priority:** P2  
**Comments:** 

**Pre-requisites:**  
On Step 2

**Test Steps:**  
1) Leave policy checkbox unchecked. 
2) Try Continue. 
3) Check policy; leave marketing unchecked. 
4) Continue.

**Test Data:**  


**Expected Result (ER):**  
- Continue blocked until policy accepted; 
- Marketing remains optional; 
- Links open in new tab without losing state.

</details>

---

<details id="tc_auth01_012">
<summary><b>TC_AUTH01_012 – Step 2 → Step 3 transition preserves state</b></summary>

**Test Scenario:** (SCN-AUTH-01) 
Email Sign-Up  
**Priority:** P2  
**Comments:** 

**Pre-requisites:**  
On Step 2 with valid inputs

**Test Steps:**  
1) Click Continue.

**Test Data:**  
Valid email + valid password + policy checked

**Expected Result (ER):**  
- Navigates to Step 3 (“You’re almost done”); 
- No field loss or unexpected reset.

</details>

---

<details id="tc_auth01_013">
<summary><b>TC_AUTH01_013 – Step 3: Resend email rate limiting & feedback</b></summary>

**Test Scenario:** (SCN-AUTH-01) 
Email Sign-Up  
**Priority:** P2  
**Comments:** Record cooldown length

**Pre-requisites:**  
On Step 3

**Test Steps:**  
1) Click Resend email twice within cooldown.

**Test Data:**  


**Expected Result (ER):**  
- First click: “Email sent” feedback; 
- Subsequent clicks within cooldown are disabled or show “Please wait” with visible countdown/message.

</details>

---

<details id="tc_auth01_014">
<summary><b>TC_AUTH01_014 – Step 3: Contact Support opens safely</b></summary>

**Test Scenario:** (SCN-AUTH-01) 
Email Sign-Up  
**Priority:** P2  
**Comments:** Use SHARED-LINKS if external

**Pre-requisites:**  
On Step 3

**Test Steps:**  
1) Click Contact Support.

**Test Data:**  


**Expected Result (ER):**  
- Support channel opens (modal, page, or mailto) in new context; 
- Step 3 remains intact.

</details>

---

<details id="tc_auth01_015">
<summary><b>TC_AUTH01_015 – Confirmation email: successful verification</b></summary>

**Test Scenario:** (SCN-AUTH-01) 
Email Sign-Up  
**Priority:** P2  
**Comments:** Attach screenshot(s)

**Pre-requisites:**  
Email inbox accessible

**Test Steps:**  
1) Open the received email. 
2) Click Confirm My Profile link.

**Test Data:**  
Confirmation email

**Expected Result (ER):**  
- Deep link opens; 
- Account becomes verified/logged in; 
- Site header updates (avatar/name); 
- Modal closes or indicates success.

</details>

---

<details id="tc_auth01_016">
<summary><b>TC_AUTH01_016 – Confirmation link expired / already used</b></summary>

**Test Scenario:** (SCN-AUTH-01) 
Email Sign-Up  
**Priority:** P2  
**Comments:** 

**Pre-requisites:**  
Use an old/used confirmation link

**Test Steps:**  
1) Click expired/used link. 
2) Observe handling.

**Test Data:**  
Expired/used token

**Expected Result (ER):**  
- Friendly error shown; 
- Option to resend or navigate to Sign-In; 
- No crash; session remains stable.

</details>

---

<details id="tc_auth01_017">
<summary><b>TC_AUTH01_017 – Multi-tab: confirmation in one tab updates the other</b></summary>

**Test Scenario:** (SCN-AUTH-01) 
Email Sign-Up  
**Priority:** P2  
**Comments:** Note if manual refresh required

**Pre-requisites:**  
Step 3 open in Tab A; email opened in Tab B

**Test Steps:**  
1) In Tab B, click Confirm. 
2) Return to Tab A.

**Test Data:**  


**Expected Result (ER):**  
- Tab A reflects logged-in state after refresh (or automatically if supported); 
- No inconsistent state.

</details>

---

<details id="tc_auth01_018">
<summary><b>TC_AUTH01_018 – Modal navigation: Back/Close preserves progress</b></summary>

**Test Scenario:** (SCN-AUTH-01) 
Email Sign-Up  
**Priority:** P2  
**Comments:** Document observed rule

**Pre-requisites:**  
On Step 2 or Step 3

**Test Steps:**  
1) Click Back or close modal; reopen via Sign in.

**Test Data:**  


**Expected Result (ER):**  
- Returning to modal restores last step (or returns to Step 1 with email remembered), per product rule; 
- No data loss beyond stated behavior.

</details>

---

<details id="tc_auth01_019">
<summary><b>TC_AUTH01_019 – Network error handling on Continue (Step 1/2)</b></summary>

**Test Scenario:** (SCN-AUTH-01) 
Email Sign-Up  
**Priority:** P2  
**Comments:** Optional resilience check

**Pre-requisites:**  
DevTools throttling (optional)

**Test Steps:**  
1) On Step 1 (or 2), click Continue with network throttled.

**Test Data:**  


**Expected Result (ER):**  
- User sees a clear retry message; 
- Modal remains responsive; 
- Inputs preserved; 
- Retry succeeds when network recovers.

</details>

---

<details id="tc_auth01_020">
<summary><b>TC_AUTH01_020 – Keyboard-only & focus trap within modal</b></summary>

**Test Scenario:** (SCN-AUTH-01) 
Email Sign-Up  
**Priority:** P2  
**Comments:** Basic A11y sanity

**Pre-requisites:**  
Modal open (any step)

**Test Steps:**  
1) Use Tab/Shift+Tab through all controls. 
2) Press Esc to close.

**Test Data:**  


**Expected Result (ER):**  
- Focus cycles inside the modal (no escape to background); 
- Esc closes; 
- Focus returns to trigger.

</details>

---

**Document version:** 1.0  
📅 **Last updated:** 2025-10-26  
✍️ **Author:** Pedro Henrique Li – QA Engineer
