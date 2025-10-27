# Test Cases – SCN-AUTH-03

**Scenario:** SCN-AUTH-03  
**Prepared by:** Pedro Henrique Li (QA — Manual)  
**Language:** English (US)  

---

<details id="tc_auth03_001">
<summary><b>TC_AUTH03_001 – Open Google SSO flow (popup opens)</b></summary>

**Test Scenario:** (SCN-AUTH-03) 
Google SSO  
**Priority:** P2  
**Comments:** Record browser & popup behavior

**Pre-requisites:**  
Auth modal visible; pop-ups allowed; 
Test Google account available

**Test Steps:**  
1) Click “Continue with Google”.

**Test Data:**  


**Expected Result (ER):**  
- Google OAuth window opens (popup or new tab) 
with Google-branded sign-in/consent; 
- Original page remains stable and focused behind.

</details>

---

<details id="tc_auth03_002">
<summary><b>TC_AUTH03_002 – Blocked pop-up handling</b></summary>

**Test Scenario:** (SCN-AUTH-03) 
Google SSO  
**Priority:** P2  
**Comments:** Document observed message

**Pre-requisites:**  
Browser pop-up blocker ON

**Test Steps:**  
1) Click “Continue with Google”.

**Test Data:**  


**Expected Result (ER):**  
- Product shows a visible prompt or 
inline error to allow pop-ups and try again; 
- No app crash; 
- Original modal usable.

</details>

---

<details id="tc_auth03_003">
<summary><b>TC_AUTH03_003 – Cancel from Google screen returns gracefully</b></summary>

**Test Scenario:** (SCN-AUTH-03) 
Google SSO  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Google OAuth window open

**Test Steps:**  
1) In Google window, click “Cancel”/close the window.

**Test Data:**  


**Expected Result (ER):**  
- SSO flow cancels cleanly; 
- Original auth modal returns to 
a stable state (no partial session); 
- User stays guest.

</details>

---

<details id="tc_auth03_004">
<summary><b>TC_AUTH03_004 – First-time sign-in (no existing local account)</b></summary>

**Test Scenario:** (SCN-AUTH-03) 
Google SSO  
**Priority:** P2  
**Comments:** Document if site requests extra profile step

**Pre-requisites:**  
Google test account not previously linked

**Test Steps:**  
1) Start Google SSO. 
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

<details id="tc_auth03_005">
<summary><b>TC_AUTH03_005 – Existing local account with same email — link or guidance</b></summary>

**Test Scenario:** (SCN-AUTH-03) 
Google SSO  
**Priority:** P2  
**Comments:** Document linking policy

**Pre-requisites:**  
Local email account exists (created via email/password); 
No prior SSO link

**Test Steps:**  
1) Start Google SSO using same email as local account.

**Test Data:**  


**Expected Result (ER):**  
- Document observed rule: either (a) account is auto-linked and user signed in, 
or (b) product prompts to sign in locally to link; 
- No duplicate account created.

</details>

---

<details id="tc_auth03_006">
<summary><b>TC_AUTH03_006 – Existing Google-linked account — direct sign-in prior link</b></summary>

**Test Scenario:** (SCN-AUTH-03) 
Google SSO  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Account already linked to Google

**Test Steps:**  
1) Start Google SSO with linked Google account.

**Test Data:**  


**Expected Result (ER):**  
- User signs in seamlessly; 
- Header/avatar updated; 
- No extra consent screens unless token refreshed.

</details>

---

<details id="tc_auth03_007">
<summary><b>TC_AUTH03_007 – Wrong Google password or challenge</b></summary>

**Test Scenario:** (SCN-AUTH-03) 
Google SSO  
**Priority:** P2  
**Comments:** Google-side error surface

**Pre-requisites:**  
Google sign-in prompt visible

**Test Steps:**  
1) Enter wrong password. 
2) Observe error.

**Test Data:**  
Invalid Google password

**Expected Result (ER):**  
- Google shows its own error UI; 
- Site remains unaffected; 
- User not signed in; 
- Retry possible.

</details>

---

<details id="tc_auth03_008">
<summary><b>TC_AUTH03_008 – Consent scopes — deny permission</b></summary>

**Test Scenario:** (SCN-AUTH-03) 
Google SSO  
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

<details id="tc_auth03_009">
<summary><b>TC_AUTH03_009 – Third-party cookies disabled — SSO resilience</b></summary>

**Test Scenario:** (SCN-AUTH-03) 
Google SSO  
**Priority:** P2  
**Comments:** Env dependent; capture banner or console note

**Pre-requisites:**  
Browser blocks third-party cookies

**Test Steps:**  
1) Attempt Google SSO.

**Test Data:**  


**Expected Result (ER):**  
- Either (a) sign-in succeeds with fallback storage method, 
or (b) product shows guidance to enable cookies and try again; 
- No silent failure.

</details>

---

<details id="tc_auth03_010">
<summary><b>TC_AUTH03_010 – Multiple windows/tabs — return focus and state</b></summary>

**Test Scenario:** (SCN-AUTH-03) 
Google SSO  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Google OAuth opens in new tab (if popup to tab)

**Test Steps:**  
1) Complete SSO. 
2) Switch back to game tab if needed.

**Test Data:**  


**Expected Result (ER):**  
- User ends up logged in on the original game tab; 
- Focus and state are intact; 
- No duplication of tabs.

</details>

---

<details id="tc_auth03_011">
<summary><b>TC_AUTH03_011 – Sign-out then sign-in again via Google</b></summary>

**Test Scenario:** (SCN-AUTH-03) 
Google SSO  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Signed in via Google

**Test Steps:**  
1) Sign out from site header. 
2) Start Google SSO again with same account.

**Test Data:**  


**Expected Result (ER):**  
- User can sign in again successfully; 
- Session re-established; 
- Header/avatar updated; 
- Prior profile persists.

</details>

---

<details id="tc_auth03_012">
<summary><b>TC_AUTH03_012 – Profile and PII safety — no email in URL/errors</b></summary>

**Test Scenario:** (SCN-AUTH-03) 
Google SSO  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Signed in via Google

**Test Steps:**  
1) Inspect URL, toasts, error banners during/after SSO.

**Test Data:**  


**Expected Result (ER):**  
- No email/PII exposed in URL query or error messages; 
- HTTPS enforced; 
- Privacy links accessible.

</details>

---

<details id="tc_auth03_013">
<summary><b>TC_AUTH03_013 – Rate-limit/throttling message (if applicable)</b></summary>

**Test Scenario:** (SCN-AUTH-03) 
Google SSO  
**Priority:** P3  
**Comments:** Optional; avoid real lockout

**Pre-requisites:**  
Trigger quick repeated SSO attempts (if safe)

**Test Steps:**  
1) Click “Continue with Google” repeatedly within short span.

**Test Data:**  


**Expected Result (ER):**  
- If a throttle exists, a graceful message appears; 
- Otherwise no crash or lock; 
- UX stays responsive.

</details>

---

<details id="tc_auth03_014">
<summary><b>TC_AUTH03_014 – Session persistence after reload</b></summary>

**Test Scenario:** (SCN-AUTH-03) 
Google SSO  
**Priority:** P2  
**Comments:** Persistence deep checks in SCN-PERSIST-01

**Pre-requisites:**  
Signed in via Google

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
