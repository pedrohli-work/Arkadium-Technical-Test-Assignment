# 🧩 Test Scenarios – Arkadium: Daily Quick Crossword (Best-Case 16–20h)

**Project Name:** Arkadium: Daily Quick Crossword  
**Client:** Arkadium Technical Challenge  
**Reference Document:** SUT: https://www.arkadium.com/games/daily-quick-crossword/  
**Prepared by:** Pedro Li  
**Creation Date:** 2025-10-24  
**Approval Date:** —  

---

## 🧭 Overview

This document defines the **Test Scenarios** designed for the Arkadium Daily Quick Crossword under the **Best-Case (Ideal 16–20h)** execution window.  
Each scenario corresponds to a functional area and maps to a set of detailed Test Cases.

---

## 📋 Scenario Summary

| **Scenario ID** | **Reference** | **Description** | **Priority** | **# of Test Cases** |
|:----------------:|:--------------|:----------------|:-------------:|:-------------------:|
| 🎮 **SCN-GAME-01** | Daily Quick Crossword | Guest Play End-to-End (Grid, Clues, Timer, Check/Autocheck, Reveal, Sound, Zoom) | 🔴 P0 | **22** |
| 🖨️ **SCN-GAME-02** | Daily Quick Crossword | Print & Legibility (Modes, Layouts, Font Sizes, Ink Saver; Zoom Independence) | 🔴 P0 | **17** |
| 🧮 **SCN-GAME-03** | Daily Quick Crossword | Check × Autocheck Decision Table | 🟠 P1 | **14** |
| ⏱️ **SCN-GAME-04** | Daily Quick Crossword | Timer State Transitions & Tab Blur | 🟠 P1 | **15** |
| 🔍 **SCN-GAME-05** | Daily Quick Crossword | Zoom & Focus Robustness | 🟠 P1 | **15** |
| 🏆 **SCN-LBD-01** | Daily Quick Crossword | Leaderboard Deep Behavior | 🟠 P1 | **17** |
| 📅 **SCN-LAND-01** | Daily Quick Crossword | Calendar Navigation, Play & Play Again, Counters, Archive Boundaries | 🟠 P1 | **16** |
| 📰 **SCN-LAND-02** | Daily Quick Crossword | Content Sections & Footer Links | 🟢 P2 | **17** |
| 🛡️ **SCN-ADS-01** | Daily Quick Crossword | Ad-Blocker Detection: “Learn how”, Whitelist, Normal Play | 🟠 P1 | **18** |
| 🎥 **SCN-ADS-02** | Daily Quick Crossword | Video Ad Controls & CLS Stress | 🟠 P1/NFR | **16** |
| 🖨️ **SCN-PRT-01** | Daily Quick Crossword | Print Matrix Exhaustive | 🟢 P2 | **18** |
| ✉️ **SCN-AUTH-01** | Daily Quick Crossword | Email Sign-Up to Confirmation | 🟢 P2 | **20** |
| 🔐 **SCN-AUTH-02** | Daily Quick Crossword | Sign-In and Forgot Password | 🟢 P2 | **18** |
| 🌐 **SCN-AUTH-03** | Daily Quick Crossword | Social Sign-In: Google | 🟢 P2 | **14** |
| 📘 **SCN-AUTH-04** | Daily Quick Crossword | Social Sign-In: Facebook | 🟢 P2 | **14** |
| 🔁 **SCN-AUTH-05** | Daily Quick Crossword | Forgot Password End-to-End | 🟢 P2 | **18** |
| 👤 **SCN-ACC-01** | Daily Quick Crossword | My Profile, Favorites, Purchases, Arkadium Plus Plans | 🟢 P2 | **21** |
| ⚠️ **SCN-ACC-02** | Daily Quick Crossword | Profile Destructive Actions | 🟢 P2 | **18** |
| 💾 **SCN-PERSIST-01** | Daily Quick Crossword | Session & Progress Persistence | 🟢 P2 | **16** |
| ♿ **SCN-A11Y-01** | Daily Quick Crossword | Keyboard-Only Journeys | 🟠 P1/NFR | **20** |
| ⚙️ **SCN-SET-01** | Daily Quick Crossword | Settings Toggles Behavior & Persistence, Restart & Exit | 🟠 P1 | **18** |

---

## 🧠 Priority Legend

| Symbol | Priority | Meaning |
|:-------:|-----------|----------|
| 🔴 | **P0 – Critical / Smoke** | Must-pass gameplay flows for core functionality |
| 🟠 | **P1 – High / Regression** | Feature-depth, UX, and non-functional validation |
| 🟢 | **P2 – Medium / Extended** | Extended coverage, account/persistence features |

---

## 🗂️ Mapping to Test Cases

| **Scenario ID** | **Example Test Cases** |
|-----------------|------------------------|
| SCN-GAME-01 | TC_GAME_001 – Start crossword<br>TC_GAME_002 – Timer check<br>TC_GAME_003 – Reveal word |
| SCN-LBD-01 | TC_LBD_001 – Post-completion leaderboard update<br>TC_LBD_002 – Entry rank validation |
| SCN-AUTH-01 | TC_AUTH_001 – Email registration flow<br>TC_AUTH_002 – Confirmation link behavior |

---

## 🧾 Notes

- The total scope covers **21 major functional and non-functional areas**, aligned with the **Best-Case (Ideal 16–20h)** exploratory and regression goals.  
- Includes both **P0–P2** priorities and **NFR-tagged** accessibility and ad resilience tests.  
- Designed for **comprehensive coverage** beyond core playability: persistence, social login, accessibility, and print quality.  
- All scenarios are intended to be **executed manually on Chrome/Edge** with multiple ad states and resolutions.

---

**Document version:** 1.0  
📅 **Last updated:** 2025-10-26  
✍️ **Author:** Pedro Li – QA Engineer
