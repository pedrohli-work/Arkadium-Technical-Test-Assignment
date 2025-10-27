# 🧪 Test Plan – Arkadium: Daily Quick Crossword 

**Product:** Arkadium – Daily Quick Crossword  
**Focus:** Worst‑case (4h) + Best‑case (16–20h) per assignment  
**Prepared by:** Pedro Henrique Li (QA — Manual)  
**Date:** 2025-10-26  

---

## 1. 🎯 Overview

This plan defines the scope, approach, environments, and deliverables for manual testing of **Arkadium’s Daily Quick Crossword**.  
The objectives are to validate core gameplay (grid/canvas, Across/Down clues, **Timer**, **Check/Autocheck**, **Reveal**, **Print**), visible integrations (**Leaderboard**, **Support**), and key UX behaviors (**Sound**, **Zoom**), ensuring the game remains fully playable as a **guest**.  
Non‑functional checks cover **ads operability** (ad‑blocker detection and whitelist flow), **accessibility** (keyboard navigation and visible focus), and **desktop responsiveness**.  
The plan includes two execution tracks required by the assignment: a **4-hour worst-case plan** to assess baseline quality and an **ideal best-case plan** for comprehensive coverage.  

SUT: https://www.arkadium.com/games/daily-quick-crossword/

---

## 2. 📦 Scope

### 2.1 ✅ Inclusions

**A) Landing page — “Best Daily Quick Crossword”**  
1) **Navigation bar**  
- Logo  
- Hamburger menu (site-wide catalog / primary navigation)  
- Primary links: “All Games,” “New,” “Best,” “Exclusive,” “Subscribers”  
- Search  
- Help & FAQs  
- Arkadium Plus  
- Shop  
- Sign in  

2) **Game module / calendar**  
- Day carousel (“Previous”, “Next”)  
- CTA buttons per day: “Play”, “Play Again”  
- “Register” indicator  
- Counters: “Total Score”, “Puzzles Solved”  
- Build version  
- Archive rules and boundaries (past and future dates)  

3) **Landing page dock**  
- Social actions: “Like,” “Dislike,” “Favorite”  
- Full screen  
- Leaderboard  
- How to Play  
- Support  

4) **Content sections**  
- Tabs: “Home”, “Crosswords”  
- Anchors: “How to Play”, “About”  
- Category chips: “Daily games,” “Brain games,” “Puzzles,” “Word,” “Crosswords”  

5) **Footer**  
- Links: “Player Support,” “Game Help Center,” “Corporate,” “Careers,” “Arkadium for Developers,” “Privacy Policy,” “Arkadium Player Agreement,” “Arkadium Plus Membership Agreement,” “Sweepstakes Rules,” “Sitemap,” “Data Usage Settings”  

6) **Advertising**  
- Display advertising  
- Arkadium Plus cards: “Try now,” “Learn more”  

**B) Authentication**  
- Sign Up (multi‑step modal: email → password & consents → confirmation email)  
- Sign In (“Welcome back”), Forgot password  
- Privacy & policy links  

**C) Account / Profile**  
- My Profile (avatar, username edit, DOB picker, country; email read‑only)  
- Newsletter preferences  
- Password update (Current/New/Confirm, reCAPTCHA)  
- Delete profile (confirmation)  
- Favorites  
- My Purchases  
- Arkadium Plus plans  

**D) Game**  
- **Global header / account state** (guest vs signed‑in)  
- **Game header**  
  - **Timer**  
  - **Game menu (hamburger):**  
    - Settings: “Show timer,” “Arrow keys change direction,” “Skip over filled squares,” “Skip to next word,” “Increase clue size,” “Display clues as a list,” “Sound,” “Clues position,” “Puzzle info.”  
    - Control actions: “Restart,” “Exit”  
    - Footer info: “More Arkadium games,” “Credits,” build version  
- **Action toolbar**  
  - **Check:** “Check letter/word/puzzle”; **Autocheck** (ON/OFF)  
  - **Reveal:** “Reveal letter/word/puzzle”  
  - Pencil (toggle)  
  - **Print (modal):** “Blank Puzzle,” “With My Entries,” “With Solution”; **Font** (Normal/Small); **Layout** (Right‑handed/Left‑handed/Large Print); **Ink Saver** slider; **Build PDF**  
- **Clues**  
  - Across/Down panels: indices, text, scroll, **active clue highlight**, “Display as a list”  
  - Clicking clue → cursor to start cell on grid  
- **Grid / canvas**  
  - Editable vs blocked cells; numbering for starts  
  - **Zoom & pan** (100/125/150/200%)  
  - **Keyboard navigation:** A–Z, Backspace, arrows, Tab / Shift+Tab, Space (toggle Across/Down), Enter, Esc (close dialogs)  
  - Footer strip: **date and author**  
- **Game dock**  
  - Social actions; **Full screen**; **Leaderboard** (All Players / My Scores; Daily/Weekly/Monthly/All Time); How to Play; **Support**  

**E) Advertising & Ad‑blocking (functional flow)**  
- Ad‑blocker detection modal (“Ad Blocker Detected” + “Learn how”)  
- Post‑whitelisting behavior  
- Video advertisements  

### 2.2 🚫 Exclusions
- Performance, load, stress testing  
- Security / penetration tests  
- Payments, checkout, billing  
- Back‑end data integrity / APIs  
- Comprehensive cross‑browser/device matrix  

### 2.3 🧱 Non‑Functional Requirements
1) **Operability & compatibility**: ad availability, no obstruction, external links, consent/data usage  
2) **Accessibility & usability**: keyboard access, focus order, desktop responsiveness, audio & zoom UX, print quality  
3) **Reliability & persistence**: session/progress, background timing  
4) **Security, privacy & compliance**: transport/data handling, rate‑limiting, policy access  

---

## 3. 🧩 Test Environments

- **Browsers:** recent desktop **Chrome** and **Edge**  
- **Configuration:** browser sound enabled; ad‑blocker state documented (**ON/OFF/Plus**)  
- **Resolutions:** 1366×768 (baseline), sanity at 1280×720 and 1920×1080.

---

## 4. 🧠 Test Strategy

### 4.1 Approach (Risk‑ & Session‑based)
- **P0 Core gameplay first**: Grid, Clues, Timer, Check/Autocheck, Reveal, Print, Sound, Zoom  
- **P1 Shell & UX**: Calendar/Landing, key menus, Leaderboard, Support  
- **P1 Environment/NFR**: Ads, ad‑blocker flow, basic accessibility & responsiveness  
- **P2 Account/Profile**: basic now; full auth/profile in best‑case plan  
- **Shared cases** (Navbar/Footer/External links/Ads/Keyboard focus) to avoid duplication; domain‑specific in GAME‑*, LAND‑*, AUTH/ACC‑* families

### 4.2 Prioritization
- **P0 (Critical to playability):** Grid, Clues, Timer, Check/Autocheck, Reveal, Print, Sound, Zoom, non‑obstructive ads  
- **P1 (High):** Calendar, Play/Play Again, Settings essentials, Full Screen, Leaderboard, Support, ad‑blocker flow, accessibility (keyboard/focus), desktop responsiveness, external links & consent  
- **P2 (Medium):** Sign up/sign in/reset, Profile basics, Favorites, Purchases, Arkadium Plus navigation, persistence, deeper accessibility

### 4.3 Techniques
- **Decision Table** – Check × Autocheck (scope × correctness × ON/OFF)  
- **State Transition** – Timer (Idle → Running → Paused → Completed), Full Screen transitions  
- **Equivalence / Boundary** – Input A–Z vs invalid; Zoom levels (100/125/150/200%); Print option combinations  
- **E2E Use Case** – Landing → Play (guest) → complete puzzle → Print → Leaderboard

### 4.4 Worst‑Case Plan (4 hours total)
**Objective:** Prove end‑to‑end guest playability; ensure critical mechanics/NFRs don’t block users.

| Duration | Focus | Success Criteria | Artifacts |
|---:|---|---|---|
| 10–15 min | **Smoke**: Landing, Play (guest), HUD visible, build/version, ads not blocking | Game loads; Play starts puzzle | 2 screenshots (landing, in‑game HUD); notes: browser/resolution/ad‑blocker/build |
| 90 min | **Game Core (P0)**: Grid, Clues, Timer, Check, Reveal, Print, Sound, Zoom | All P0 pass; ≥1 valid PDF | Short clips (timer pause/resume; Check×Autocheck; Zoom 100→150/200); PDF (“With My Entries” + Large Print/Ink Saver) |
| 20–30 min | **Landing/UX (P1)**: Calendar, Play Again, Counters | Navigation works; counters update; no state loss | Screenshots (calendar before/after; counters); optional clip Play Again |
| 20–30 min | **Env/NFR (P1)**: Ad‑blocker modal + “Learn how” | Modal appears; whitelist enables play; no ad/HUD overlap | Short video (modal → Learn how → reload); screenshot after whitelist; CLS notes |
| 30 min | **Defects & Evidence** | Clear tickets; minimal P0 retest | Defect log (IDs, steps, expected vs actual, env, attachments); retest notes |
| 5–10 min | **Status note** | Concise summary delivered | One‑pager (P0/P1 status, risks, recs) |

### 4.5 Best‑Case Plan (16–20 hours)
**Objective:** Comprehensive P0/P1 and representative P2 coverage, with variations and persistence.

**Day 1 (6h)**  
- Exploratory charter (1h) – map UI states, refine risks  
- Grid, clues, timer (2h) – EP/BVA + state transitions  
- Check & Autocheck (1.5h) – full decision table  
- Sound (0.5h) – toggle + tab mute  
- Zoom (1h) – 100/125/150/200; focus/legibility; **no impact on print**

**Day 2 (6h)**  
- Reveal (1.5h) – letter/word/puzzle; leaderboard eligibility rules  
- Printing (2h) – all combinations: Mode/Layout/Font/Ink Saver; validate legibility/no truncation  
- Settings & Full Screen (1h) – toggles; Restart/Exit; focus preservation  
- Leaderboard & Support (1h) – views & periods; open/close without side effects

**Day 3 (4–6h)**  
- Persistence (1h) – reload/close‑reopen/return rules (or document reset)  
- Landing archive & counters (1h) – boundaries for dates; counters update after completion  
- Accessibility essentials (1.5h) – keyboard‑only, tab order, focus visibility, basic live‑regions  
- Account & profile (1–2h) – email sign‑up→confirmation, sign‑in/reset, profile edit, favorites sync, Plus plans  
- Mobile sanity (0.5–1h) – touch, VKB, basic render

**Exit Criteria (Best‑Case):** P0/P1 executed + representative P2; traceability SUT→scenarios→cases; consolidated defect report with evidence & recommendations

---

## 5. 🐞 Defect Summary

### 5.1 Status Overview
- Execution pending for this submission.

### 5.2 Top Issues 
- Grid/clue sync under zoom;  
- Ad‑Blocker gating and whitelist flow;  
- Leaderboard refresh;  
- Print legibility/wrapping;  
- Basic keyboard accessibility. 

### 5.3 Defect Log (Template)
| ID | Area | Title | Steps | Expected | Actual | Priority | Status |
|----|------|-------|-------|---------|--------|---------|--------|
| DEF‑001 | — | — | — | — | — | — | Not Executed |

---

## 6. 👀 Observations & Comments

### 6.1 Assumptions
- Desktop Chrome/Edge; 
- Ad‑Blocker states ON/OFF/Plus; 
- Sound enabled; 

### 6.2 Notable Behaviors 
- The game may preload ads and defer UI interactivity for a short time after DOM ready.  
- Cookie/consent overlays can re-appear on navigation; tests and execution will dismiss them non-disruptively.  

### 6.3 UX / Accessibility Opportunities
- Ensure visible focus on all actionable controls (toolbar buttons, menu items, clue list).  
- Keyboard-only path: navigate clue list, toggle Across/Down, trigger Check/Reveal without a mouse.  
- Zoom at 150–200% preserves clue legibility and grid alignment.  

### 6.4 Risks & Watch‑items
- Ad/Consent overlays: can intermittently block header and game toolbar actions.  
- Content variability: clue texts and counts shift daily; avoid brittle assertions in execution.  
- Timer side-effects: pausing/resuming and tab backgrounding may affect state.  
- Leaderboard availability: rate limiting or cache may delay updates after finishing a puzzle.  

### 6.5 Follow‑ups / Test Debt
- Execute worst‑case P0/P1; 
- Confirm leaderboard rules for eligibility after using “Reveal”.  
- Validate print output across all combinations (Font/Layout/Ink Saver).

---

**Prepared by:**  
**Pedro Henrique Li – QA Engineer**  
📅 2025-10-26
