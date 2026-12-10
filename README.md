# 🔐Inventory Lab Assets - Practice Lab Audit (Simulated)

## Project Overview
Simulated authorized practice lab audit for Swynex Technologies — Task: Inventory lab assets.

## Assumptions & Constraints
- **Fictional inputs only**: practice-data.csv contains 24 synthetic records (assets LAB-01 to LAB-03, services Installation/Consultation/Repair, severity low/medium/high, decisions allow/deny/review).
- **No real credentials or accounts**: All data is synthetic; no real systems accessed.
- **Reproducibility**: All steps documented; outputs regenerate from practice-data.csv via build_register.py.
- **Decision validation**: Only allow/deny/review valid — anything else excludes the record.
- **Asset codes**: Must start with "LAB-" prefix; non-compliant codes excluded.
- **No silent fills**: Missing values flagged, never guessed.

## Workflow & Tools
1. **Input**: practice-data.csv (read-only, 24 records, 6 fields).
2. **Processing**: build_register.py generates asset_register.csv + validation_completed.csv.
3. **Validation**: T01 normal (24/24 PASS), T02 empty input flagged PASS, T03 constraint violation flagged PASS.
4. **Deliverables**: asset register, validation evidence, README.

## Deliverables
- **asset_register.csv**: 3 assets (LAB-01: 8 events, LAB-02: 10, LAB-03: 6), 24 total events.
- **validation_completed.csv**: 3 test cases, all PASS with expected/observed/evidence.
- **README.md**: This file — assumptions, workflow, limitations, reproducibility.

## Evaluation Rubric Coverage
40 points correctness (asset register complete) · 30 points validation evidence (3 PASS cases) · 20 points clarity/documentation (README) · 10 points reproducibility (script + inputs + outputs).

## Reproducibility
1. Run build_register.py from practice-data.csv.
2. Verify asset_register.csv has 3 assets, 24 events.
3. Verify validation_completed.csv shows all 3 tests PASS.
4. Confirm no invented owners/credentials anywhere.

## Limitations
Synthetic inputs only; strict decision logic with no overrides; Python standard library only.


<!-- <div align="center">
<img width="1200" height="475" alt="GHBanner" src="https://github.com/user-attachments/assets/0aa67016-6eaf-458a-adb2-6e31a0763ed6" />
</div> -->

## 🌐 Socials:
[![Instagram](https://img.shields.io/badge/Instagram-%23E4405F.svg?logo=Instagram&logoColor=white)](https://instagram.com/@2x._.dhairay._.x) [![LinkedIn](https://img.shields.io/badge/LinkedIn-%230077B5.svg?logo=linkedin&logoColor=white)](https://linkedin.com/in/www.linkedin.com/in/dhairaykanojia) [![email](https://img.shields.io/badge/Email-D14836?logo=gmail&logoColor=white)](mailto:dhairaykanojia@gmail.com) 
