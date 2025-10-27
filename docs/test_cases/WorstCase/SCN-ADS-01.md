# 🛡️ Test Cases – Ad-Blocker Detection: “Learn how”, Whitelist, Normal Play (SCN-ADS-01)

**Scenario:** SCN-ADS-01 – Ad-Blocker Detection  
**Prepared by:** Pedro Henrique Li (QA — Manual)  
**Language:** English (US)  

---

<details id="tc_ads01_001">
<summary><b>TC_ADS01_001 – Detection modal appears when blocker ON</b></summary>

**Test Scenario:** (SCN-ADS-01) Ad-Blocker Detection  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Blocker ON (any); Landing not cached

**Test Steps:**  
1) Open SUT.

**Test Data:**  
Blocker: Any ON

**Expected Result:**  
- “Ad Blocker Detected” modal appears;
- Gameplay is gated until resolved;
- Page behind remains stable.

</details>

---

<details id="tc_ads01_002">
<summary><b>TC_ADS01_002 – “Learn how” opens guidance safely</b></summary>

**Test Scenario:** (SCN-ADS-01) Ad-Blocker Detection  
**Priority:** P1  
**Comments:** Use SHARED-LINKS for deep link checks

**Pre-requisites:**  
Modal visible; Pop-ups allowed

**Test Steps:**  
1) Click Learn how.

**Test Data:**  
N/A

**Expected Result:**  
- Help opens in a new tab (or panel) with blocker-specific steps;
- The detection modal remains open and unchanged in the original tab.

</details>

---

<details id="tc_ads01_003">
<summary><b>TC_ADS01_003 – Whitelist (generic) → refresh → game playable</b></summary>

**Test Scenario:** (SCN-ADS-01) Ad-Blocker Detection  
**Priority:** P1  
**Comments:** Attach before/after screenshots

**Pre-requisites:**  
Modal visible; Blocker supports whitelisting

**Test Steps:**  
1) Follow guide to allowlist arkadium.com.
2) Refresh original tab.

**Test Data:**  
N/A

**Expected Result:**  
- Detection modal no longer appears after refresh;
- The Play CTA is enabled and responsive;
- In-game HUD is visible; no blocking overlays.

</details>

---

<details id="tc_ads01_004">
<summary><b>TC_ADS01_004 – AdBlock allowlist flow</b></summary>

**Test Scenario:** (SCN-ADS-01) Ad-Blocker Detection  
**Priority:** P1  
**Comments:** Record exact menu path used

**Pre-requisites:**  
AdBlock installed & ON

**Test Steps:**  
1) From “Learn how”, follow AdBlock allowlist steps.
2) Refresh.

**Test Data:**  
Blocker: AdBlock

**Expected Result:**  
- Game loads normally;
- Detection modal does not appear;
- Ads may render;
- Controls remain usable.

</details>

---

<details id="tc_ads01_005">
<summary><b>TC_ADS01_005 – AdBlock Plus allowlist flow</b></summary>

**Test Scenario:** (SCN-ADS-01) Ad-Blocker Detection  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Adblock Plus ON

**Test Steps:**  
1) Follow Adblock Plus guide to allowlist.
2) Refresh.

**Test Data:**  
Blocker: ABP

**Expected Result:**  
Same ER as TC_ADS01_004.

</details>

---

<details id="tc_ads01_006">
<summary><b>TC_ADS01_006 – uBlock Origin allowlist flow</b></summary>

**Test Scenario:** (SCN-ADS-01) Ad-Blocker Detection  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
uBlock ON

**Test Steps:**  
1) Add site to Trusted/Whitelist (uBO).
2) Refresh.

**Test Data:**  
Blocker: uBO

**Expected Result:**  
Same ER as TC_ADS01_004.

</details>

---

<details id="tc_ads01_007">
<summary><b>TC_ADS01_007 – Ghostery allowlist flow</b></summary>

**Test Scenario:** (SCN-ADS-01) Ad-Blocker Detection  
**Priority:** P1  
**Comments:** —

**Pre-requisites:**  
Ghostery ON

**Test Steps:**  
1) Allow/Trust site in Ghostery.
2) Refresh.

**Test Data:**  
Blocker: Ghostery

**Expected Result:**  
Same ER as TC_ADS01_004.

</details>

---

<details id="tc_ads01_008">
<summary><b>TC_ADS01_008 – Edge Tracking Prevention exception</b></summary>

**Test Scenario:** (SCN-ADS-01) Ad-Blocker Detection  
**Priority:** P1  
**Comments:** Product-dependent UI

**Pre-requisites:**  
Edge; Tracking Prevention = Balanced/Strict

**Test Steps:**  
1) Add arkadium.com to Exceptions per help.
2) Refresh.

**Test Data:**  
Browser: Microsoft Edge

**Expected Result:**  
- Game loads without detection modal;
- Play works;
- HUD usable.

</details>

---

<details id="tc_ads01_009">
<summary><b>TC_ADS01_009 – False positive: no extension installed</b></summary>

**Test Scenario:** (SCN-ADS-01) Ad-Blocker Detection  
**Priority:** P1  
**Comments:** Note OS/browser version

**Pre-requisites:**  
No extensions; Fresh session

**Test Steps:**  
1) Open SUT. If modal shows, follow guidance.
2) Refresh.

**Test Data:**  
N/A

**Expected Result:**  
- No modal should appear;
- If it appears, following guide resolves it;
- Otherwise log as potential defect.

</details>

---

<details id="tc_ads01_010">
<summary><b>TC_ADS01_010 – Modal close behavior (no bypass of gating)</b></summary>

**Test Scenario:** (SCN-ADS-01) Ad-Blocker Detection  
**Priority:** P1  
**Comments:** Product-specific

**Pre-requisites:**  
Modal visible

**Test Steps:**  
1) Try closing with X/Esc/outside.

**Test Data:**  
N/A

**Expected Result:**  
- If product policy gates play, the modal cannot be bypassed with X/Esc/outside.
- If closing is allowed, gameplay remains gated and the Play CTA stays disabled until the site is allowlisted.
- Document policy.

</details>

---

<details id="tc_ads01_011">
<summary><b>TC_ADS01_011 – Post-whitelist: ads render, no obstruction/CLS</b></summary>

**Test Scenario:** (SCN-ADS-01) Ad-Blocker Detection  
**Priority:** P1  
**Comments:** Capture short clip if CLS occurs

**Pre-requisites:**  
Whitelist applied; Game loaded

**Test Steps:**  
1) Observe page load and in-game.
2) Watch for ad loads.

**Test Data:**  
N/A

**Expected Result:**  
- Ads never cover Play/HUD/inputs;
- Primary controls do not visibly move out of their original hit area during ad load;
- The page remains responsive.

</details>

---

<details id="tc_ads01_012">
<summary><b>TC_ADS01_012 – Video ad controls and focus</b></summary>

**Test Scenario:** (SCN-ADS-01) Ad-Blocker Detection  
**Priority:** P1  
**Comments:** Do not interact beyond close

**Pre-requisites:**  
Video ad appears post-allowlist

**Test Steps:**  
1) Use mute/pause/close.
2) Click ad (opens advertiser).
3) Return to game.

**Test Data:**  
N/A

**Expected Result:**  
- Mute/Pause/Close respond;
- Clicking the ad opens a new tab;
- Returning focus leaves the game state intact;
- Closing the ad returns to the game HUD ready state;
- Audio respects mute.

</details>

---

<details id="tc_ads01_013">
<summary><b>TC_ADS01_013 – Keyboard access to ad frames (basic A11y)</b></summary>

**Test Scenario:** (SCN-ADS-01) Ad-Blocker Detection  
**Priority:** P1  
**Comments:** Deep A11y in SHARED-A11Y

**Pre-requisites:**  
Ad frame visible

**Test Steps:**  
1) Use Tab/Shift+Tab near ad.

**Test Data:**  
N/A

**Expected Result:**  
- Focus is not trapped inside ad iframes;
- Tab/Shift+Tab can leave the ad and reach game controls.

</details>

---

<details id="tc_ads01_014">
<summary><b>TC_ADS01_014 – Re-enable blocker → detection returns</b></summary>

**Test Scenario:** (SCN-ADS-01) Ad-Blocker Detection  
**Priority:** P1  
**Comments:** Confirms reversibility

**Pre-requisites:**  
Game playable after whitelist

**Test Steps:**  
1) Turn blocker ON again for site.
2) Refresh.

**Test Data:**  
Blocker ON

**Expected Result:**  
- Detection modal reappears after turning the blocker ON and refreshing;
- Gameplay is gated again consistently.

</details>

---

<details id="tc_ads01_015">
<summary><b>TC_ADS01_015 – Arkadium Plus subscriber: no disruptive ads (if available)</b></summary>

**Test Scenario:** (SCN-ADS-01) Ad-Blocker Detection  
**Priority:** P1  
**Comments:** Product-dependent; use a Plus test account only; do not purchase.

**Pre-requisites:**  
Logged in as Plus

**Test Steps:**  
1) Open SUT.
2) Start game.

**Test Data:**  
Account tier: Plus

**Expected Result:**  
- Game loads without detection modal;
- No disruptive ads;
- HUD unobstructed throughout.

</details>

---

<details id="tc_ads01_016">
<summary><b>TC_ADS01_016 – Learn-how content accuracy (spot check)</b></summary>

**Test Scenario:** (SCN-ADS-01) Ad-Blocker Detection  
**Priority:** P3  
**Comments:** Light content check

**Pre-requisites:**  
Help page opened

**Test Steps:**  
1) Skim guidance for chosen blocker.

**Test Data:**  
AdBlock/uBO/etc.

**Expected Result:**  
- The help page references the correct extension/browser names and icons;
- Steps are coherent;
- Any links open safely.

</details>

---

<details id="tc_ads01_017">
<summary><b>TC_ADS01_017 – Modal stacking & background inertness</b></summary>

**Test Scenario:** (SCN-ADS-01) Ad-Blocker Detection  
**Priority:** P2  
**Comments:** If not reproducible in your environment, mark N/A.

**Pre-requisites:**  
Another in-site modal open

**Test Steps:**  
1) With background modal open, trigger detection (or simulate).

**Test Data:**  
N/A

**Expected Result:**  
- Ad-blocker modal appears on top (z-index);
- Background is inert (no scroll/click bleed);
- Closing returns to prior state.

</details>

---

<details id="tc_ads01_018">
<summary><b>TC_ADS01_018 – No infinite reload / stable performance</b></summary>

**Test Scenario:** (SCN-ADS-01) Ad-Blocker Detection  
**Priority:** P2  
**Comments:** Sanity/perf check

**Pre-requisites:**  
Whitelisting just applied

**Test Steps:**  
1) Refresh multiple times.
2) Start Play.

**Test Data:**  
N/A

**Expected Result:**  
- No refresh loops;
- Consistent behavior across multiple reloads;
- Detection behaves consistently after allowlisting.

</details>

---

**Document version:** 1.0  
📅 **Last updated:** 2025-10-26  
✍️ **Author:** Pedro Henrique Li – QA Engineer
