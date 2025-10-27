# Test Cases – SCN-LAND-02

**Scenario:** SCN-LAND-02  
**Prepared by:** Pedro Henrique Li (QA — Manual)  
**Language:** English (US)  

---

<details id="tc_land02_001">
<summary><b>TC_LAND02_001 – Content sections render without blocking elements</b></summary>

**Test Scenario:** (SCN-LAND-02) 
Content & Footer  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Landing page loaded (guest or signed-in)

**Test Steps:**  
1) Scroll through the landing page. 
2) Observe “Home”/“Crosswords” content blocks.

**Test Data:**  


**Expected Result (ER):**  
- Content blocks are visible; 
- No modal or banner obstructs reading or scrolling; 
- Page is responsive.

</details>

---

<details id="tc_land02_002">
<summary><b>TC_LAND02_002 – Tabs: switch Home ↔ Crosswords and back</b></summary>

**Test Scenario:** (SCN-LAND-02) 
Content & Footer  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Landing page loaded

**Test Steps:**  
1) Click “Crosswords”. 
2) Observe content. 
3) Click “Home”.

**Test Data:**  


**Expected Result (ER):**  
- Tab switch updates visible content; 
- No layout break; 
- Returning to Home restores expected section without page reload.

</details>

---

<details id="tc_land02_003">
<summary><b>TC_LAND02_003 – Anchor: “How to Play” scrolls to section</b></summary>

**Test Scenario:** (SCN-LAND-02) 
Content & Footer  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Landing page loaded; 
Anchors present

**Test Steps:**  
1) Click “How to Play” (anchor). 
2) Observe scroll and section heading.

**Test Data:**  


**Expected Result (ER):**  
- Page scrolls smoothly; 
- The “How to Play” heading is brought into view; 
- URL hash (if used) updates; 
- Back button returns to prior position.

</details>

---

<details id="tc_land02_004">
<summary><b>TC_LAND02_004 – Anchor: “About” scrolls to section</b></summary>

**Test Scenario:** (SCN-LAND-02) 
Content & Footer  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Landing page loaded; 
Anchors present

**Test Steps:**  
1) Click “About”. 
2) Observe scroll and content.

**Test Data:**  


**Expected Result (ER):**  
- “About” section comes into view; 
- No content overlap; 
- Back button restores prior scroll position.

</details>

---

<details id="tc_land02_005">
<summary><b>TC_LAND02_005 – Category chips navigate to curated lists</b></summary>

**Test Scenario:** (SCN-LAND-02) 
Content & Footer  
**Priority:** P2  
**Comments:** Use SHARED-LINKS for destination checks

**Pre-requisites:**  
Landing page loaded; 
Chips visible

**Test Steps:**  
1) Click “Daily games”. 
2) Verify destination loads. 
3) Use browser Back.

**Test Data:**  
Chip: any (e.g., Daily games)

**Expected Result (ER):**  
- Correct curated page opens with relevant listing; 
- Browser Back returns to the landing page in a stable state.

</details>

---

<details id="tc_land02_006">
<summary><b>TC_LAND02_006 – Player Support link opens safely</b></summary>

**Test Scenario:** (SCN-LAND-02) 
Content & Footer  
**Priority:** P2  
**Comments:** New-tab behavior may vary; document observed rule

**Pre-requisites:**  
Footer visible

**Test Steps:**  
1) Click “Player Support”.

**Test Data:**  


**Expected Result (ER):**  
- Page opens correctly (no 404); 
- Ideally in a new tab; 
- Original landing tab remains unchanged and focused if the new tab is used.

</details>

---

<details id="tc_land02_007">
<summary><b>TC_LAND02_007 – Game Help Center link opens safely</b></summary>

**Test Scenario:** (SCN-LAND-02) 
Content & Footer  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Footer visible

**Test Steps:**  
1) Click “Game Help Center”.

**Test Data:**  


**Expected Result (ER):**  
- Destination Help Center opens without error; 
- Original landing state is preserved in the prior tab.

</details>

---

<details id="tc_land02_008">
<summary><b>TC_LAND02_008 – Corporate / Careers / Developers links</b></summary>

**Test Scenario:** (SCN-LAND-02) 
Content & Footer  
**Priority:** P2  
**Comments:** Use SHARED-LINKS if you maintain a link map

**Pre-requisites:**  
Footer visible

**Test Steps:**  
1) Click “Corporate”. 
2) Click “Careers”. 
3) Click “Arkadium for Developers”.

**Test Data:**  


**Expected Result (ER):**  
- Each destination opens without error/404; 
- Navigation leaves the landing page intact in its tab when opening new tabs.

</details>

---

<details id="tc_land02_009">
<summary><b>TC_LAND02_009 – Privacy Policy served over HTTPS</b></summary>

**Test Scenario:** (SCN-LAND-02) 
Content & Footer  
**Priority:** P2  
**Comments:** Same HTTPS check applies to the next two cases

**Pre-requisites:**  
Footer visible

**Test Steps:**  
1) Click “Privacy Policy”.

**Test Data:**  


**Expected Result (ER):**  
- Policy page loads over HTTPS; 
- Content renders; 
- Original landing page remains available.

</details>

---

<details id="tc_land02_010">
<summary><b>TC_LAND02_010 – Player Agreement served over HTTPS</b></summary>

**Test Scenario:** (SCN-LAND-02) 
Content & Footer  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Footer visible

**Test Steps:**  
1) Click “Arkadium Player Agreement”.

**Test Data:**  


**Expected Result (ER):**  
- Agreement page loads over HTTPS; 
- No certificate warnings; 
- Content visible.

</details>

---

<details id="tc_land02_011">
<summary><b>TC_LAND02_011 – Plus Membership Agreement served over HTTPS</b></summary>

**Test Scenario:** (SCN-LAND-02) 
Content & Footer  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Footer visible

**Test Steps:**  
1) Click “Arkadium Plus Membership Agreement”.

**Test Data:**  


**Expected Result (ER):**  
- Page loads over HTTPS; 
- Content visible; 
- Landing page state preserved.

</details>

---

<details id="tc_land02_012">
<summary><b>TC_LAND02_012 – Sweepstakes Rules and Sitemap open correctly</b></summary>

**Test Scenario:** (SCN-LAND-02) 
Content & Footer  
**Priority:** P2  
**Comments:** Document observed tab behavior

**Pre-requisites:**  
Footer visible

**Test Steps:**  
1) Click “Sweepstakes Rules”. 
2) Click “Sitemap”.

**Test Data:**  


**Expected Result (ER):**  
- Both destinations load successfully (no 404); 
- Links behave consistently (new tab vs same tab); 
- Landing state preserved.

</details>

---

<details id="tc_land02_013">
<summary><b>TC_LAND02_013 – Data Usage Settings opens and is operable</b></summary>

**Test Scenario:** (SCN-LAND-02) 
Content & Footer  
**Priority:** P2  
**Comments:** Consent banner should not block anchors/links

**Pre-requisites:**  
Footer visible

**Test Steps:**  
1) Click “Data Usage Settings”. 
2) Inspect preferences. 
3) Close/Save.

**Test Data:**  


**Expected Result (ER):**  
- Data Usage panel/page opens; 
- Preferences are visible and actionable; 
- Closing returns you to the landing page without content loss.

</details>

---

<details id="tc_land02_014">
<summary><b>TC_LAND02_014 – Keyboard access to content anchors (basic a11y)</b></summary>

**Test Scenario:** (SCN-LAND-02) 
Content & Footer  
**Priority:** P2  
**Comments:** Deep a11y is in SCN-A11Y-01

**Pre-requisites:**  
Landing page loaded

**Test Steps:**  
1) Use Tab/Shift+Tab to reach “How to Play”/“About”. 
2) Activate via Enter/Space.

**Test Data:**  


**Expected Result (ER):**  
- Anchors are reachable with keyboard; 
- Visible focus is present; 
- Activation scrolls to the correct section; 
- Focus remains visible post-scroll.

</details>

---

<details id="tc_land02_015">
<summary><b>TC_LAND02_015 – Footer links are keyboard reachable and operable</b></summary>

**Test Scenario:** (SCN-LAND-02) 
Content & Footer  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Footer visible

**Test Steps:**  
1) Use Tab/Shift+Tab to navigate footer links. 
2) Activate any link.

**Test Data:**  


**Expected Result (ER):**  
- Footer links receive visible focus, can be activated from keyboard, and open their destination; 
- Landing state is preserved in the prior tab if a new tab is used.

</details>

---

<details id="tc_land02_016">
<summary><b>TC_LAND02_016 – No broken links (visual check, no 404 pages)</b></summary>

**Test Scenario:** (SCN-LAND-02) 
Content & Footer  
**Priority:** P2  
**Comments:** Mark N/A if offline or blocked by network policy

**Pre-requisites:**  
Landing page loaded

**Test Steps:**  
1) Spot-check several footer links (policies/help).

**Test Data:**  


**Expected Result (ER):**  
- Pages load with valid content (no “Not Found”/404 screen); 
- Titles and branding match Arkadium or intended destination.

</details>

---

<details id="tc_land02_017">
<summary><b>TC_LAND02_017 – Back navigation returns to correct scroll position</b></summary>

**Test Scenario:** (SCN-LAND-02) 
Content & Footer  
**Priority:** P2  
**Comments:** —

**Pre-requisites:**  
Any anchor destination visited on the landing

**Test Steps:**  
1) Click an anchor (e.g., “How to Play”). 
2) Press browser Back.

**Test Data:**  


**Expected Result (ER):**  
- Browser Back returns to the previous scroll position on the landing; 
- User context is preserved.

</details>

---

**Document version:** 1.0  
📅 **Last updated:** 2025-10-26  
✍️ **Author:** Pedro Henrique Li – QA Engineer
