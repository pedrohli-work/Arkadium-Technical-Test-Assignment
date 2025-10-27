# Test Cases – SCN-AUTH-04

**Scenario:** SCN-AUTH-04  
**Prepared by:** Pedro Henrique Li (QA — Manual)  
**Language:** English (US)  

---

<details id="tc_auth04_001">
<summary><b>TC_AUTH04_001 – Open Facebook SSO flow (popup opens)</b></summary>

**Test Scenario:** (SCN-AUTH-04) 
Facebook SSO  
**Priority:** P2  
**Comments:** Record browser & popup behavior

**Pre-requisites:**  
Auth modal visible; 
Pop-ups allowed; 
Test Facebook account available

**Test Steps:**  
1) Click “Continue with Facebook”.

**Test Data:**  


**Expected Result (ER):**  
- Facebook OAuth window opens (popup or new tab) 
with Facebook-branded sign-in/consent; 
- Original page remains stable behind.

</details>

---

<details id="tc_auth04_002">
<summary><b>TC_AUTH04_002 – Blocked pop-up handling</b></summary>

**Test Scenario:** (SCN-AUTH-04) 
Facebook SSO  
**Priority:** P2  
**Comments:** Document observed message

**Pre-requisites:**  
Browser pop-up blocker ON

**Test Steps:**  
1) Click “Continue with Facebook”.

**Test Data:**  


**Expected Result (ER):**  
- Product shows a visible prompt or inline 
error to allow pop-ups and try again; 
- No app crash; 
- Original modal usable.

</details>

---

<details id="tc_auth04_003">
<summary><b>TC_AUTH04_003 – Cancel from Facebook window returns gracefully</b></summary>

**Test Scenario:** (SCN-AUTH-04) 
Facebook SSO  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Facebook OAuth window open

**Test Steps:**  
1) In the Facebook window, click “Cancel” or close the window.

**Test Data:**  


**Expected Result (ER):**  
- SSO flow cancels cleanly; 
- Original auth modal returns to 
a stable state (no partial session); 
- User remains guest.

</details>

---

<details id="tc_auth04_004">
<summary><b>TC_AUTH04_004 – First-time sign-in (no existing local account)</b></summary>

**Test Scenario:** (SCN-AUTH-04) 
Facebook SSO  
**Priority:** P2  
**Comments:** Document if site requests extra profile step

**Pre-requisites:**  
Facebook test account not previously linked

**Test Steps:**  
1) Start Facebook SSO. 
2) Select test account. 
3) Consent if prompted.

**Test Data:**  


**Expected Result (ER):**  
- User is signed in on return; 
- Site header/avatar reflects logged-in state; 
- No additional password step required; 
- Session persists after reload.

</details>

---

<details id="tc_auth04_005">
<summary><b>TC_AUTH04_005 – Existing local account with same email — link or guidance</b></summary>

**Test Scenario:** (SCN-AUTH-04) 
Facebook SSO  
**Priority:** P2  
**Comments:** Document linking policy

**Pre-requisites:**  
Local email/password account exists with same email; 
No prior SSO link

**Test Steps:**  
1) Start Facebook SSO using same email.

**Test Data:**  


**Expected Result (ER):**  
- Document observed rule: either (a) account auto-links and user signs in, 
or (b) product prompts to sign in locally to link; 
- No duplicate account created.

</details>

---

<details id="tc_auth04_006">
<summary><b>TC_AUTH04_006 – Existing Facebook-linked account — direct sign-in</b></summary>

**Test Scenario:** (SCN-AUTH-04) 
Facebook SSO  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Account already linked to Facebook

**Test Steps:**  
1) Start Facebook SSO with the linked account.

**Test Data:**  


**Expected Result (ER):**  
- User signs in seamlessly; 
- Header/avatar updated; 
- No extra consent screens unless token refreshed.

</details>

---

<details id="tc_auth04_007">
<summary><b>TC_AUTH04_007 – Wrong Facebook password or checkpoint/2FA challenge</b></summary>

**Test Scenario:** (SCN-AUTH-04) 
Facebook SSO  
**Priority:** P2  
**Comments:** Do not bypass 2FA policies

**Pre-requisites:**  
Facebook sign-in prompt visible

**Test Steps:**  
1) Enter wrong password (or trigger checkpoint). 
2) Observe error/flow.

**Test Data:**  
Invalid FB password 
(or checkpoint)

**Expected Result (ER):**  
- Facebook shows its own error/challenge UI; 
- Site remains unaffected; 
- User not signed in; 
- Retry possible.

</details>

---

<details id="tc_auth04_008">
<summary><b>TC_AUTH04_008 – Deny permissions on consent screen</b></summary>

**Test Scenario:** (SCN-AUTH-04) 
Facebook SSO  
**Priority:** P2  
**Comments:** Document exact message

**Pre-requisites:**  
Consent screen shown

**Test Steps:**  
1) Click “Cancel”/deny permissions.

**Test Data:**  


**Expected Result (ER):**  
- Flow returns with a handled error; 
- Site shows a clear message and remains usable; 
- User not signed in.

</details>

---

<details id="tc_auth04_009">
<summary><b>TC_AUTH04_009 – Third-party cookies / ITP blocked — resilience</b></summary>

**Test Scenario:** (SCN-AUTH-04) 
Facebook SSO  
**Priority:** P2  
**Comments:** Env dependent; capture banner or console note

**Pre-requisites:**  
Browser blocks third-party cookies (or ITP strict)

**Test Steps:**  
1) Attempt Facebook SSO.

**Test Data:**  


**Expected Result (ER):**  
- Either (a) sign-in succeeds via fallback, 
or (b) product shows guidance to enable cookies; 
- No silent failure.

</details>

---

<details id="tc_auth04_010">
<summary><b>TC_AUTH04_010 – Multiple windows/tabs — return focus and state</b></summary>

**Test Scenario:** (SCN-AUTH-04) 
Facebook SSO  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Facebook OAuth opened in a new tab

**Test Steps:**  
1) Complete SSO. 
2) Switch back to game tab if needed.

**Test Data:**  


**Expected Result (ER):**  
- User ends up logged in on the original game tab; 
- Focus and state are intact; 
- No duplicate tabs remain open unnecessarily.

</details>

---

<details id="tc_auth04_011">
<summary><b>TC_AUTH04_011 – Sign-out then sign-in again via Facebook</b></summary>

**Test Scenario:** (SCN-AUTH-04) 
Facebook SSO  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Signed in via Facebook

**Test Steps:**  
1) Sign out from header. 
2) Start Facebook SSO again with same account.

**Test Data:**  


**Expected Result (ER):**  
- User can sign in again successfully; 
- Session re-established; 
- Header/avatar updated; 
- Prior profile data persists.

</details>

---

<details id="tc_auth04_012">
<summary><b>TC_AUTH04_012 – Profile/PII safety — no email in URL or error text</b></summary>

**Test Scenario:** (SCN-AUTH-04) 
Facebook SSO  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Signed in via Facebook

**Test Steps:**  
1) Inspect URL, toasts, error banners during/after SSO.

**Test Data:**  


**Expected Result (ER):**  
- No email/PII exposed in URL query or error messages; 
- HTTPS enforced; 
- Privacy/terms links accessible.

</details>

---

<details id="tc_auth04_013">
<summary><b>TC_AUTH04_013 – Rate-limit/throttling message (if applicable)</b></summary>

**Test Scenario:** (SCN-AUTH-04) 
Facebook SSO  
**Priority:** P3  
**Comments:** Optional; avoid real lockout

**Pre-requisites:**  
Trigger quick repeated SSO attempts (if safe)

**Test Steps:**  
1) Click “Continue with Facebook” repeatedly within short span.

**Test Data:**  


**Expected Result (ER):**  
- If throttle exists, a graceful message appears; 
- Otherwise no crash or lock; 
- UX remains responsive.

</details>

---

<details id="tc_auth04_014">
<summary><b>TC_AUTH04_014 – Session persistence after reload</b></summary>

**Test Scenario:** (SCN-AUTH-04) 
Facebook SSO  
**Priority:** P2  
**Comments:** Persistence deep checks in SCN-PERSIST-01

**Pre-requisites:**  
Signed in via Facebook

**Test Steps:**  
1) Reload the page. 
2) Return to the game view.

**Test Data:**  


**Expected Result (ER):**  
- User remains signed in; 
- Header/avatar unchanged; 
- No need to re-consent.

</details>

---

**Document version:** 1.0  
📅 **Last updated:** 2025-10-26  
✍️ **Author:** Pedro Henrique Li – QA Engineer
