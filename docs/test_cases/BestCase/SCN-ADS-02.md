# Test Cases – SCN-ADS-02

**Scenario:** SCN-ADS-02  
**Prepared by:** Pedro Henrique Li (QA — Manual)  
**Language:** English (US)  
 
---

<details id="tc_ads02_001">
<summary><b>TC_ADS02_001 – Video ad surfaces and gates gameplay (baseline)</b></summary>

**Test Scenario:** (SCN-ADS-02) 
Video Ads  
**Priority:** P1/NFR  
**Comments:** If no video creative in session, mark N/A

**Pre-requisites:**  
Ads enabled; 
Not Plus; 
Detection modal previously cleared

**Test Steps:**  
1) Open SUT and start the game. 
2) If a video ad appears, observe gating behavior.

**Test Data:**  


**Expected Result (ER):**  
- Video ad surface appears before gameplay; 
- Game inputs are gated until ad finishes/closes;  
- No crash.

</details>

---

<details id="tc_ads02_002">
<summary><b>TC_ADS02_002 – Timer pause during video ad</b></summary>

**Test Scenario:** (SCN-ADS-02) 
Video Ads  
**Priority:** P1/NFR  
**Comments:** Timer deep checks in SCN-GAME-04

**Pre-requisites:**  
Game loaded; 
Timer running; 
Trigger a video ad

**Test Steps:**  
1) Note timer value. 
2) Start a flow that shows a video ad. 
3) Observe timer during ad.

**Test Data:**  


**Expected Result (ER):**  
- Timer is paused while the video ad is visible; 
- It resumes immediately after the ad closes.

</details>

---

<details id="tc_ads02_003">
<summary><b>TC_ADS02_003 – Mute control mutes ad audio and respects state</b></summary>

**Test Scenario:** (SCN-ADS-02) 
Video Ads  
**Priority:** P1/NFR  
**Comments:** Game Sound toggle is separate (see next)

**Pre-requisites:**  
Video ad playing with audio

**Test Steps:**  
1) Click the ad’s Mute. 
2) Verify silence. 
3) Unmute.

**Test Data:**  


**Expected Result (ER):**  
- Ad audio mutes instantly and stays muted until unmuted; 
- Unmuting restores audio; 
- No leakage to game sounds.

</details>

---

<details id="tc_ads02_004">
<summary><b>TC_ADS02_004 – Game Sound OFF vs ad audio (isolation)</b></summary>

**Test Scenario:** (SCN-ADS-02) 
Video Ads  
**Priority:** P1/NFR  
**Comments:** Document observed rule

**Pre-requisites:**  
Game Settings → Sound OFF; 
Trigger video ad

**Test Steps:**  
1) Turn Sound OFF in Settings. 
2) Trigger a video ad.

**Test Data:**  


**Expected Result (ER):**  
- Document observed rule: ad audio is independent 
and may still play unless muted in the ad; 
- Game click/typing sounds remain off.

</details>

---

<details id="tc_ads02_005">
<summary><b>TC_ADS02_005 – Pause/Play control on ad works and preserves position</b></summary>

**Test Scenario:** (SCN-ADS-02) 
Video Ads  
**Priority:** P1/NFR  
**Comments:** —

**Pre-requisites:**  
Video ad with pause control

**Test Steps:**  
1) Pause the ad. 
2) Wait 3s. 
3) Play/resume.

**Test Data:**  


**Expected Result (ER):**  
- Playback pauses; 
- Time position is preserved; 
- Resume continues from the paused position; 
- No desync.

</details>

---

<details id="tc_ads02_006">
<summary><b>TC_ADS02_006 – Skippable ad: countdown and Skip behavior</b></summary>

**Test Scenario:** (SCN-ADS-02) 
Video Ads  
**Priority:** P1/NFR  
**Comments:** —

**Pre-requisites:**  
Skippable video ad appears

**Test Steps:**  
1) Observe countdown. 
2) Click Skip when enabled.

**Test Data:**  


**Expected Result (ER):**  
- Skip button becomes enabled after the countdown; 
- Clicking Skip closes the ad cleanly and returns to game.

</details>

---

<details id="tc_ads02_007">
<summary><b>TC_ADS02_007 – Unskippable ad: completes and returns to game</b></summary>

**Test Scenario:** (SCN-ADS-02) 
Video Ads  
**Priority:** P1/NFR  
**Comments:** —

**Pre-requisites:**  
Unskippable video ad appears

**Test Steps:**  
1) Let the ad play to completion. 
2) Observe return to game.

**Test Data:**  


**Expected Result (ER):**  
- On completion, ad closes automatically; 
- Game regains focus; 
- HUD is interactable; 
- No residual overlay.

</details>

---

<details id="tc_ads02_008">
<summary><b>TC_ADS02_008 – Close button is visible, clickable, correct hit area</b></summary>

**Test Scenario:** (SCN-ADS-02) 
Video Ads  
**Priority:** P1/NFR  
**Comments:** —

**Pre-requisites:**  
Any video ad surface with close control

**Test Steps:**  
1) Attempt to close using the X/Close when allowed.

**Test Data:**  


**Expected Result (ER):**  
- Close control is visible and operable; 
- Hit target is sufficient; 
- Ad closes without leaving an invisible overlay intercepting clicks.

</details>

---

<details id="tc_ads02_009">
<summary><b>TC_ADS02_009 – Clickthrough opens advertiser in new tab and preserves game state</b></summary>

**Test Scenario:** (SCN-ADS-02) 
Video Ads  
**Priority:** P1/NFR  
**Comments:** Do not interact beyond initial click

**Pre-requisites:**  
Video ad visible

**Test Steps:**  
1) Click in-ad clickthrough area. 
2) Return to game tab.

**Test Data:**  


**Expected Result (ER):**  
- Advertiser opens in a new browser tab; 
- Game tab remains unchanged; 
- Returning focus leaves the game ready to continue.

</details>

---

<details id="tc_ads02_010">
<summary><b>TC_ADS02_010 – CLS on ad load: primary controls do not move out of hit area</b></summary>

**Test Scenario:** (SCN-ADS-02) 
Video Ads  
**Priority:** P1/NFR  
**Comments:** Capture a short clip if shift observed

**Pre-requisites:**  
Video ad will load while on landing or in-game

**Test Steps:**  
1) Watch as ad loads. 
2) Track Play/HUD control positions.

**Test Data:**  


**Expected Result (ER):**  
- Primary controls (Play/HUD/inputs) do not visibly 
shift out of their original hit areas during ad load; 
- Page remains responsive.

</details>

---

<details id="tc_ads02_011">
<summary><b>TC_ADS02_011 – CLS on ad dismiss: no jump in controls after close</b></summary>

**Test Scenario:** (SCN-ADS-02) 
Video Ads  
**Priority:** P1/NFR  
**Comments:** —

**Pre-requisites:**  
Video ad visible

**Test Steps:**  
1) Close the ad. 
2) Observe Play/HUD positions immediately after close.

**Test Data:**  


**Expected Result (ER):**  
- Closing the ad does not cause a visible 
position jump of primary controls; 
- No accidental clicks due to layout shift.

</details>

---

<details id="tc_ads02_012">
<summary><b>TC_ADS02_012 – Multiple ads back-to-back do not stack overlays</b></summary>

**Test Scenario:** (SCN-ADS-02) 
Video Ads  
**Priority:** P1/NFR  
**Comments:** —

**Pre-requisites:**  
Session that can show consecutive ads

**Test Steps:**  
1) Trigger two ads sequentially.

**Test Data:**  


**Expected Result (ER):**  
- Each ad opens and closes cleanly; 
- No stale overlay blocks the HUD; 
-Controls remain clickable.

</details>

---

<details id="tc_ads02_013">
<summary><b>TC_ADS02_013 – Slow or failed ad load is handled gracefully</b></summary>

**Test Scenario:** (SCN-ADS-02) 
Video Ads  
**Priority:** P2/NFR  
**Comments:** Env-dependent; mark N/A if not feasible

**Pre-requisites:**  
Throttle network or simulate failure (if possible)

**Test Steps:**  
1) Trigger a video ad with slow/failed load.

**Test Data:**  


**Expected Result (ER):**  
- Spinner/placeholder appears; 
- Game does not freeze; 
- Eventual timeout or fallback is graceful; 
- User can recover (close/continue).

</details>

---

<details id="tc_ads02_014">
<summary><b>TC_ADS02_014 – Keyboard focus not trapped in ad iframes (Tab/Shift+Tab)</b></summary>

**Test Scenario:** (SCN-ADS-02) 
Video Ads  
**Priority:** P1/NFR  
**Comments:** Deep a11y in SCN-A11Y-01

**Pre-requisites:**  
Video ad visible

**Test Steps:**  
1) Use Tab/Shift+Tab while the ad is shown.

**Test Data:**  


**Expected Result (ER):**  
- Focus can enter the ad controls but is not trapped; 
- User can Tab back to game controls after closing; 
- Esc behaves as expected if supported.

</details>

---

<details id="tc_ads02_015">
<summary><b>TC_ADS02_015 – Viewport resize/zoom during ad does not break UI</b></summary>

**Test Scenario:** (SCN-ADS-02) 
Video Ads  
**Priority:** P1/NFR  
**Comments:** —

**Pre-requisites:**  
Video ad playing

**Test Steps:**  
1) Resize window and/or use browser zoom. 
2) Close ad.

**Test Data:**  


**Expected Result (ER):**  
- Ad scales or letterboxes appropriately; 
- Close control remains reachable; 
- On close, game layout is intact and focus returns to HUD.

</details>

---

<details id="tc_ads02_016">
<summary><b>TC_ADS02_016 – Reload or navigate away mid-ad does not crash</b></summary>

**Test Scenario:** (SCN-ADS-02) 
Video Ads  
**Priority:** P2/NFR  
**Comments:** —

**Pre-requisites:**  
Session with ad visible

**Test Steps:**  
1) While ad is visible, reload page or navigate Home then back.

**Test Data:**  


**Expected Result (ER):**  
- App does not crash/hang; 
- On return, game is usable; 
- Ad flow restarts cleanly if required by policy.

</details>

---

**Document version:** 1.0  
📅 **Last updated:** 2025-10-26  
✍️ **Author:** Pedro Henrique Li – QA Engineer
