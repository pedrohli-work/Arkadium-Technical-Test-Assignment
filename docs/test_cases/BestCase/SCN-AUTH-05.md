# Test Cases – SCN-AUTH-05

**Scenario:** SCN-AUTH-05  
**Prepared by:** Pedro Henrique Li (QA — Manual)  
**Language:** English (US)  

---

<details id="tc_auth05_001">
<summary><b>TC_AUTH05_001 – Open “Forgot password” from Sign-In</b></summary>

**Test Scenario:** (SCN-AUTH-05) 
Forgot Password  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Auth modal open at Sign-In step

**Test Steps:**  
1) Click “Forgot password”.

**Test Data:**  


**Expected Result (ER):**  
- Forgot password view opens; 
- Email input visible; 
- Close/Back returns to Sign-In without side effects.

</details>

---

<details id="tc_auth05_002">
<summary><b>TC_AUTH05_002 – Request reset for existing email</b></summary>

**Test Scenario:** (SCN-AUTH-05) 
Forgot Password  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Known account email

**Test Steps:**  
1) Enter a valid, existing email. 
2) Submit.

**Test Data:**  
Existing email (e.g., test+fp@domain.com)

**Expected Result (ER):**  
- Success message displayed (non-PII); 
- Email is sent to the address; 
- No login state change.

</details>

---

<details id="tc_auth05_003">
<summary><b>TC_AUTH05_003 – Request reset for unknown email</b></summary>

**Test Scenario:** (SCN-AUTH-05) 
Forgot Password  
**Priority:** P2  
**Comments:** Privacy-friendly response

**Pre-requisites:**  
Email not registered

**Test Steps:**  
1) Enter a non-registered email. 
2) Submit.

**Test Data:**  
Unknown email (e.g., nosuch@domain.com)

**Expected Result (ER):**  
- Generic, non-PII response (e.g., “If an account exists…”); 
- No indication whether email exists; 
- No errors.

</details>

---

<details id="tc_auth05_004">
<summary><b>TC_AUTH05_004 – Email delivery basics (link + branding)</b></summary>

**Test Scenario:** (SCN-AUTH-05) 
Forgot Password  
**Priority:** P2  
**Comments:** Env-dependent; mark N/A if inbox unavailable

**Pre-requisites:**  
Access to the inbox for existing email

**Test Steps:**  
1) Open inbox. 
2) Locate reset email. 
3) Open it.

**Test Data:**  


**Expected Result (ER):**  
- Email arrives with appropriate subject/sender; 
- Contains a single actionable reset link; 
- No sensitive data beyond display name.

</details>

---

<details id="tc_auth05_005">
<summary><b>TC_AUTH05_005 – Open reset link → Reset form renders</b></summary>

**Test Scenario:** (SCN-AUTH-05) 
Forgot Password  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Received reset email

**Test Steps:**  
1) Click the reset link.

**Test Data:**  


**Expected Result (ER):**  
- Reset page opens over HTTPS; 
- Shows password/new confirm fields; 
- No exposure of email or token in UI; 
- Token in URL query only.

</details>

---

<details id="tc_auth05_006">
<summary><b>TC_AUTH05_006 – Password policy enforced on reset</b></summary>

**Test Scenario:** (SCN-AUTH-05) 
Forgot Password  
**Priority:** P2  
**Comments:** Reuse same policy as sign-up

**Pre-requisites:**  
Reset form visible

**Test Steps:**  
1) Enter password < 8 chars. 
2) Enter without uppercase. 
3) Enter valid per policy.

**Test Data:**  
Short strings; no-uppercase; valid

**Expected Result (ER):**  
- Invalid inputs show inline errors; 
- “Continue/Save” disabled until valid; valid input enables submit.

</details>

---

<details id="tc_auth05_007">
<summary><b>TC_AUTH05_007 – Show/Hide password toggles work</b></summary>

**Test Scenario:** (SCN-AUTH-05) 
Forgot Password  
**Priority:** P3  
**Comments:** Optional UX check

**Pre-requisites:**  
Reset form visible

**Test Steps:**  
1) Toggle Show/Hide on New/Confirm. 
2) Observe field masking.

**Test Data:**  


**Expected Result (ER):**  
- Password fields toggle between masked/unmasked safely; 
- No clipboard auto-copy; 
- Masking restored on page refresh.

</details>

---

<details id="tc_auth05_008">
<summary><b>TC_AUTH05_008 – Confirm mismatch prevented</b></summary>

**Test Scenario:** (SCN-AUTH-05) 
Forgot Password  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Reset form visible

**Test Steps:**  
1) Enter valid “New”. 
2) Enter non-matching “Confirm”. 
3) Submit.

**Test Data:**  
Two different valid strings

**Expected Result (ER):**  
- Form blocks submit or returns clear inline error; 
- No password change occurs until values match.

</details>

---

<details id="tc_auth05_009">
<summary><b>TC_AUTH05_009 – Successful reset updates credentials</b></summary>

**Test Scenario:** (SCN-AUTH-05) 
Forgot Password  
**Priority:** P2  
**Comments:** Document observed rule

**Pre-requisites:**  
Reset form visible with valid inputs

**Test Steps:**  
1) Enter valid New/Confirm (match). 
2) Submit.

**Test Data:**  


**Expected Result (ER):**  
- Success screen or redirect to Sign-In; 
- Password updated server-side; 
- No automatic sign-in unless product design says otherwise (document rule).

</details>

---

<details id="tc_auth05_010">
<summary><b>TC_AUTH05_010 – Sign-in with new password succeeds</b></summary>

**Test Scenario:** (SCN-AUTH-05) 
Forgot Password  
**Priority:** P2  
**Comments:** Persistence deep checks in SCN-PERSIST-01

**Pre-requisites:**  
Password successfully reset

**Test Steps:**  
1) Open Sign-In. 
2) Enter email + new password. 
3) Submit.

**Test Data:**  
Email + new password

**Expected Result (ER):**  
- User is signed in; 
- Header/avatar updates; 
- Session persists after reload.

</details>

---

<details id="tc_auth05_011">
<summary><b>TC_AUTH05_011 – Old password no longer valid</b></summary>

**Test Scenario:** (SCN-AUTH-05) 
Forgot Password  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Password successfully reset

**Test Steps:**  
1) Attempt Sign-In with old password.

**Test Data:**  
Email + old password

**Expected Result (ER):**  
- Error message shown (non-PII); 
- Access denied; 
- No lockout unless policy.

</details>

---

<details id="tc_auth05_012">
<summary><b>TC_AUTH05_012 – Expired/used reset link handling</b></summary>

**Test Scenario:** (SCN-AUTH-05) 
Forgot Password  
**Priority:** P2  
**Comments:** Env-dependent; may need to wait TTL or reuse link

**Pre-requisites:**  
An older reset link available

**Test Steps:**  
1) Open an expired or already-used link.

**Test Data:**  


**Expected Result (ER):**  
- Clear error state; 
- Offer to request a new link; 
- No partial login; 
- Security preserved.

</details>

---

<details id="tc_auth05_013">
<summary><b>TC_AUTH05_013 – Multiple requests → newest token wins</b></summary>

**Test Scenario:** (SCN-AUTH-05) 
Forgot Password  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Request two reset emails in sequence

**Test Steps:**  
1) Request reset #1. 
2) Request reset #2. 
3) Use link #1, then #2.

**Test Data:**  


**Expected Result (ER):**  
- Link #1 rejected as expired/invalid; 
- Link #2 accepted; 
- Only the most recent token is valid.

</details>

---

<details id="tc_auth05_014">
<summary><b>TC_AUTH05_014 – Rate-limit/cooldown on resend (if present)</b></summary>

**Test Scenario:** (SCN-AUTH-05) 
Forgot Password  
**Priority:** P3  
**Comments:** Optional; document rule if none

**Pre-requisites:**  
Forgot view visible

**Test Steps:**  
1) Click “Resend email” repeatedly.

**Test Data:**  


**Expected Result (ER):**  
- Reasonable throttle message shown; 
- UI remains responsive; no spam.

</details>

---

<details id="tc_auth05_015">
<summary><b>TC_AUTH05_015 – Cross-tab/session consistency</b></summary>

**Test Scenario:** (SCN-AUTH-05) 
Forgot Password  
**Priority:** P3  
**Comments:** Optional; good to document behavior

**Pre-requisites:**  
Reset form opened in Tab A

**Test Steps:**  
1) Complete reset in Tab A. 
2) In Tab B (old Sign-In), attempt login with new password.

**Test Data:**  


**Expected Result (ER):**  
- Login succeeds with new password; 
- Any “reset in progress” state in other tabs clears without error.

</details>

---

<details id="tc_auth05_016">
<summary><b>TC_AUTH05_016 – Token tampering — invalid token rejected</b></summary>

**Test Scenario:** (SCN-AUTH-05) 
Forgot Password  
**Priority:** P2  
**Comments:** Safe negative test

**Pre-requisites:**  
Reset URL visible

**Test Steps:**  
1) Alter token in URL (e.g., remove chars). 
2) Load page.

**Test Data:**  
Modified token URL

**Expected Result (ER):**  
- Page shows invalid/expired token message; 
- No password change form; 
- Link to request a new email is available.

</details>

---

<details id="tc_auth05_017">
<summary><b>TC_AUTH05_017 – Privacy & security hygiene</b></summary>

**Test Scenario:** (SCN-AUTH-05) 
Forgot Password  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Reset journey in progress

**Test Steps:**  
1) Observe URLs, toasts, and errors throughout flow.

**Test Data:**  


**Expected Result (ER):**  
- No email/PII appears in URLs or error messages; 
- All pages load via HTTPS; 
- Privacy/terms links accessible.

</details>

---

<details id="tc_auth05_018">
<summary><b>TC_AUTH05_018 – Cancel/Back returns gracefully from reset</b></summary>

**Test Scenario:** (SCN-AUTH-05) 
Forgot Password  
**Priority:** P3  
**Comments:** Optional UX check

**Pre-requisites:**  
Reset form visible

**Test Steps:**  
1) Click Back/close. 
2) Return to Sign-In.

**Test Data:**  


**Expected Result (ER):**  
- User returns to Sign-In cleanly; 
- No partial changes; 
- Can re-initiate reset if desired.

</details>

---

**Document version:** 1.0  
📅 **Last updated:** 2025-10-26  
✍️ **Author:** Pedro Henrique Li – QA Engineer
