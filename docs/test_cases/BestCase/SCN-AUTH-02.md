# Test Cases – SCN-AUTH-02

**Scenario:** SCN-AUTH-02  
**Prepared by:** Pedro Henrique Li (QA — Manual)  
**Language:** English (US)  

---

<details id="tc_auth02_001">
<summary><b>TC_AUTH02_001 – Open Auth; route existing email to “Welcome back”</b></summary>

**Test Scenario:** (SCN-AUTH-02) 
Sign-In & Forgot PW  
**Priority:** P2  
**Comments:** 

**Pre-requisites:**  
Landing loaded; 
Guest state

**Test Steps:**  
1) Click Sign in. 
2) In Step 1, enter a known existing email. 
3) Click Continue.

**Test Data:**  
Existing account email

**Expected Result (ER):**  
- User is routed to Sign-In / Welcome back (password form); 
- Email is shown; Step 2 (signup) is not shown.

</details>

---

<details id="tc_auth02_002">
<summary><b>TC_AUTH02_002 – Close Sign-In modal (X/Esc/outside) returns focus</b></summary>

**Test Scenario:** (SCN-AUTH-02) 
Sign-In & Forgot PW  
**Priority:** P2  
**Comments:** A11y focus return

**Pre-requisites:**  
Modal open on Welcome back

**Test Steps:**  
1) Close via X; reopen. 
2) Close via Esc; reopen. 
3) Click outside modal.

**Test Data:**  


**Expected Result (ER):**  
- Modal closes cleanly by all methods; 
- Focus returns to trigger; 
- User remains guest.

</details>

---

<details id="tc_auth02_003">
<summary><b>TC_AUTH02_003 – Password field: show/hide preserves value</b></summary>

**Test Scenario:** (SCN-AUTH-02) 
Sign-In & Forgot PW  
**Priority:** P2  
**Comments:** 

**Pre-requisites:**  
On Welcome back

**Test Steps:**  
1) Type a password. 
2) Toggle show/hide.

**Test Data:**  
Abcdefgh1

**Expected Result (ER):**  
- Toggling reveals/obscures without clearing; 
- Caret position preserved.

</details>

---

<details id="tc_auth02_004">
<summary><b>TC_AUTH02_004 – Whitespace handling in password</b></summary>

**Test Scenario:** (SCN-AUTH-02) 
Sign-In & Forgot PW  
**Priority:** P2  
**Comments:** Record observed rule

**Pre-requisites:**  
On Welcome back

**Test Steps:**  
1) Paste password with leading/trailing spaces. 
2) Click Continue.

**Test Data:**  
" Abcdefgh1 "

**Expected Result (ER):**  
- Leading/trailing spaces are not silently introduced into the credential; 
- Behavior documented.

</details>

---

<details id="tc_auth02_005">
<summary><b>TC_AUTH02_005 – Continue button enablement</b></summary>

**Test Scenario:** (SCN-AUTH-02) 
Sign-In & Forgot PW  
**Priority:** P2  
**Comments:** Product-specific

**Pre-requisites:**  
On Welcome back

**Test Steps:**  
1) Observe Continue disabled by default. 
2) Type 1–2 chars; observe state. 
3) Type a full password; observe state.

**Test Data:**  
A, Ab, Abcdefgh1

**Expected Result (ER):**  
- Continue stays disabled until minimum input rule (if any) is met; 
- Enables with a plausible password length.

</details>

---

<details id="tc_auth02_006">
<summary><b>TC_AUTH02_006 – Invalid password shows clear, non-PII error</b></summary>

**Test Scenario:** (SCN-AUTH-02) 
Sign-In & Forgot PW  
**Priority:** P2  
**Comments:** Capture exact message

**Pre-requisites:**  
Existing email at Welcome back

**Test Steps:**  
1) Enter an incorrect password. 
2) Click Continue.

**Test Data:**  
Wrong password

**Expected Result (ER):**  
- Error message appears (no PII disclosure); 
- User remains on the form; 
- No lockout on first failure.

</details>

---

<details id="tc_auth02_007">
<summary><b>TC_AUTH02_007 – Multiple invalid attempts → rate-limit/lockout (if any)</b></summary>

**Test Scenario:** (SCN-AUTH-02) 
Sign-In & Forgot PW  
**Priority:** P2  
**Comments:** Product-dependent

**Pre-requisites:**  
As above

**Test Steps:**  
1) Submit wrong password N times.

**Test Data:**  
Wrong password xN

**Expected Result (ER):**  
- If policy exists, user is rate-limited/locked with a clear message and next steps; 
- If not, document “no lockout observed.”

</details>

---

<details id="tc_auth02_008">
<summary><b>TC_AUTH02_008 – Successful sign-in → session & header state</b></summary>

**Test Scenario:** (SCN-AUTH-02) 
Sign-In & Forgot PW  
**Priority:** P2  
**Comments:** Screenshot header

**Pre-requisites:**  
Valid account credentials

**Test Steps:**  
1) Enter correct password. 
2) Click Continue.

**Test Data:**  
Valid password

**Expected Result (ER):**  
- User signs in; 
- Modal closes or transitions; 
- Header shows logged-in state (avatar/name); 
- Session persists on reload.

</details>

---

<details id="tc_auth02_009">
<summary><b>TC_AUTH02_009 – SSO-only account guidance (if applicable)</b></summary>

**Test Scenario:** (SCN-AUTH-02) 
Sign-In & Forgot PW  
**Priority:** P2  
**Comments:** Product-dependent

**Pre-requisites:**  
Account created via Google/Facebook

**Test Steps:**  
1) Attempt to sign in with a local password.

**Test Data:**  


**Expected Result (ER):**  
- User sees guidance to use SSO provider (or can set a local password per product rule); 
- No dead-end.

</details>

---

<details id="tc_auth02_010">
<summary><b>TC_AUTH02_010 – Forgot password: request reset email</b></summary>

**Test Scenario:** (SCN-AUTH-02) 
Sign-In & Forgot PW  
**Priority:** P2  
**Comments:** 

**Pre-requisites:**  
Welcome back visible

**Test Steps:**  
1) Click Forgot password. 
2) Enter existing email. 
3) Submit.

**Test Data:**  
Existing email

**Expected Result (ER):**  
- Confirmation message appears (“email sent”); 
- No credential leakage; modal remains stable.

</details>

---

<details id="tc_auth02_011">
<summary><b>TC_AUTH02_011 – Forgot password: non-existent email handling</b></summary>

**Test Scenario:** (SCN-AUTH-02) 
Sign-In & Forgot PW  
**Priority:** P2  
**Comments:** Security best practice

**Pre-requisites:**  
Forgot PW form

**Test Steps:**  
1) Enter an unknown email. 
2) Submit.

**Test Data:**  
Unknown email

**Expected Result (ER):**  
- Generic confirmation (no disclosure whether the email exists); 
- UX remains consistent.

</details>

---

<details id="tc_auth02_012">
<summary><b>TC_AUTH02_012 – Reset email link: successful password reset</b></summary>

**Test Scenario:** (SCN-AUTH-02) 
Sign-In & Forgot PW  
**Priority:** P2  
**Comments:** Attach screenshots

**Pre-requisites:**  
Inbox accessible

**Test Steps:**  
1) Open reset email. 
2) Click link. 
3) Set a new valid password.

**Test Data:**  
NewPassWord9

**Expected Result (ER):**  
- Reset flow opens; 
- Password rules enforced; 
- Success message; 
- User can now sign in with the new password.

</details>

---

<details id="tc_auth02_013">
<summary><b>TC_AUTH02_013 – Reset email: expired/invalid token</b></summary>

**Test Scenario:** (SCN-AUTH-02) 
Sign-In & Forgot PW  
**Priority:** P2  
**Comments:** 

**Pre-requisites:**  
Use an old/used reset link

**Test Steps:**  
1) Click expired/used link.

**Test Data:**  


**Expected Result (ER):**  
- Friendly error; 
- Offer to request a new reset; 
- No crash; session stable.

</details>

---

<details id="tc_auth02_014">
<summary><b>TC_AUTH02_014 – New password rules enforced in reset form</b></summary>

**Test Scenario:** (SCN-AUTH-02) 
Sign-In & Forgot PW  
**Priority:** P2  
**Comments:** Match sign-up rules

**Pre-requisites:**  
On reset form

**Test Steps:**  
1) Try <8 chars or no uppercase. 
2) Enter valid rule set.

**Test Data:**  
abc123, abcdefgh, Abcdefgh1

**Expected Result (ER):**  
- Inline rule indicators update; 
- Submit only enables with valid rules; 
- Success proceeds.

</details>

---

<details id="tc_auth02_015">
<summary><b>TC_AUTH02_015 – Post-reset: sign in with new password</b></summary>

**Test Scenario:** (SCN-AUTH-02) 
Sign-In & Forgot PW  
**Priority:** P2  
**Comments:** 

**Pre-requisites:**  
Reset completed

**Test Steps:**  
1) Return to Sign-In. 
2) Enter email + new password. 
3) Continue.

**Test Data:**  
New password

**Expected Result (ER):**  
- Sign-in succeeds with the new password; 
- Old password no longer works (optional check).

</details>

---

<details id="tc_auth02_016">
<summary><b>TC_AUTH02_016 – Keyboard-only flow & focus trap</b></summary>

**Test Scenario:** (SCN-AUTH-02) 
Sign-In & Forgot PW  
**Priority:** P2  
**Comments:** Basic A11y sanity

**Pre-requisites:**  
Any auth step

**Test Steps:**  
1) Use Tab/Shift+Tab through controls. 
2) Press Enter on primary action. 
3) Press Esc to close.

**Test Data:**  


**Expected Result (ER):**  
- Focus stays within the modal; 
- Enter triggers the focused action; 
- Esc closes and returns focus to trigger.

</details>

---

<details id="tc_auth02_017">
<summary><b>TC_AUTH02_017 – Network error handling on Continue</b></summary>

**Test Scenario:** (SCN-AUTH-02) 
Sign-In & Forgot PW  
**Priority:** P2  
**Comments:** Optional resilience

**Pre-requisites:**  
DevTools throttle (optional)

**Test Steps:**  
1) On Welcome back, click Continue while throttled.

**Test Data:**  


**Expected Result (ER):**  
- Clear error/toast; 
- Input preserved; 
- User can retry; 
- No freeze.

</details>

---

<details id="tc_auth02_018">
<summary><b>TC_AUTH02_018 – Session persistence after reload</b></summary>

**Test Scenario:** (SCN-AUTH-02) 
Sign-In & Forgot PW  
**Priority:** P2  
**Comments:** 

**Pre-requisites:**  
Signed in from TC_AUTH02_008 or 015

**Test Steps:**  
1) Refresh the page.

**Test Data:**  


**Expected Result (ER):**  
- User remains signed in; 
- Header reflects logged-in state; 
- No unexpected logout.

</details>

---

**Document version:** 1.0  
📅 **Last updated:** 2025-10-26  
✍️ **Author:** Pedro Henrique Li – QA Engineer
