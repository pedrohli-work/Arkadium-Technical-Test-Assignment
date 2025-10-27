# 🧩 Test Scenarios – Arkadium: Daily Quick Crossword (Worst-Case 4h)

**Project Name:** Arkadium: Daily Quick Crossword  
**Client:** Arkadium Technical Challenge  
**Reference Document:** SUT: https://www.arkadium.com/games/daily-quick-crossword/  
**Prepared by:** Pedro Li  
**Creation Date:** 2025-10-24  
**Approval Date:** —  

---

## 🧭 Overview

This document defines the **Test Scenarios** for the Arkadium Daily Quick Crossword, scoped to the **Worst-Case (4 hours)** execution window.  
Each scenario corresponds to a functional area and maps to detailed Test Cases.  
The focus is on **P0 (Critical)** and **P1 (High)** coverage, with **P2** listed for completeness.

---

## 📋 Scenario Summary

| **Scenario ID** | **Reference** | **Description** | **Priority** | **# of Test Cases** |
|:---------------:|:-------------:|:-----------------:|:------------:|:-------------------:|
| 🛡️ **SCN-ADS-01** | Daily Quick Crossword | Ad-Blocker Detection: “Learn how”, Whitelist, Normal Play | 🟠 P1 | **18** |
| 🎮 **SCN-GAME-01** | Daily Quick Crossword | Guest Play End-to-End (Grid, Clues, Timer, Check/Autocheck, Reveal, Sound, Zoom) | 🔴 P0 | **22** |
| 🖨️ **SCN-GAME-02** | Daily Quick Crossword | Print & Legibility (Modes, Layouts, Font Sizes, Ink Saver; Zoom Independence) | 🔴 P0 | **17** |
| 📅 **SCN-LAND-01** | Daily Quick Crossword | Calendar Navigation, Play/Play Again, Counters, Archive Boundaries | 🟠 P1 | **16** |
| ⚙️ **SCN-SET-01** | Daily Quick Crossword | Settings Toggles Behavior & Persistence, Restart & Exit | 🟠 P1 | **18** |
| ✉️ **SCN-AUTH-01** | Daily Quick Crossword | Email Sign‑Up to Confirmation | 🟢 P2 | **20** |
| 🔐 **SCN-AUTH-02** | Daily Quick Crossword | Sign‑In and Forgot Password | 🟢 P2 | **18** |
| 👤 **SCN-ACC-01** | Daily Quick Crossword | My Profile, Favorites, Purchases, Arkadium Plus Plans | 🟢 P2 | **21** |

---

## 🧠 Priority Legend

| Symbol | Priority | Meaning |
|:------:|--------|---------|
| 🔴 | **P0 – Critical / Smoke** | Must‑pass gameplay flows for basic playability |
| 🟠 | **P1 – High / Regression** | High‑impact UX/NFR (ads, landing, settings) |
| 🟢 | **P2 – Medium / Extended** | Auth/Profile and secondary flows (out of 4h scope) |

---

## 🧾 Notes

- This is the **Scenario**‑only extract for the **Worst‑Case (4h)** manual run.  
- Detailed **Test Cases** (steps, data, expected results).  
- Execution order for 4h window: **P0 → P1**. **P2** listed for transparency and future coverage.

---

**Document version:** 1.0  
📅 **Last updated:** 2025-10-26  
✍️ **Author:** Pedro Li – QA Engineer
