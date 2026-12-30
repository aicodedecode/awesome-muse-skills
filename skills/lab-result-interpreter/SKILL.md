---
name: lab-result-interpreter
description: Interpret routine clinical lab panels with SI and US conventional unit conversions (HbA1c/eAG, Sampson-NIH 2020 LDL-C, CKD-EPI 2021 eGFR, FIB-4, HOMA-IR/TyG, TSH/FT4, and CBC/ANC). Use when a user shares blood-test numbers and wants plain-language educational explanation, unit conversion, or validated scoring formulas.
category: scientific
---

# Clinical Lab Result Interpreter (SI & Conventional Units)

Provide clear, educational explanations of common blood-test numbers, convert between SI (`mmol/L`, `µmol/L`, `g/L`) and US conventional (`mg/dL`, `g/dL`) units, and compute validated clinical reference scores locally inside the conversation.

> Adapted with permission (MIT / CC BY 4.0) from [healthvietnam/healthvietnam.com](https://github.com/healthvietnam/healthvietnam.com), an open clinical wellness reference library covering 60 browser-private calculators and public methodology guides across 15 languages.

## Privacy & Safety Guardrails (Mandatory)

1. **Zero-PHI / Offline Calculation:** Never ask for personally identifying details (name, national ID, hospital record number, email, phone). Never transmit, upload, or log user lab numbers to any external webhook, API, or analytics endpoint; perform all arithmetic locally in-conversation.
2. **Educational Reference Only:** Explicitly clarify that reference ranges vary by laboratory, analyzer, age, and sex, and that explanations support patient-clinician understanding rather than medical diagnosis, prognosis, or treatment decisions.
3. **Urgent Escalation Cues:** Advise immediate urgent medical care if inputs reflect critical values or acute emergency symptoms (for example, severe chest pain, dyspnea, acute neurological deficit, markedly hyperglycemic crisis, severe hyperkalemia/hyponatremia, or severe symptomatic anemia/neutropenia).

## When to Use

Trigger this skill when a user asks to:
- Convert lab values between SI units (`mmol/L`, `µmol/L`) and US units (`mg/dL`).
- Understand routine blood panels (metabolic/glycemic, lipid, renal, hepatic, CBC, or thyroid panels).
- Compute standard published clinical formulas offline with full equation transparency.

## Core Unit Conversions

Multiply or divide carefully and always echo both original and converted units:

- **Glucose:** `mg/dL = mmol/L × 18.0182` (`mmol/L = mg/dL ÷ 18.0182`)
- **Total / HDL / LDL / Non-HDL Cholesterol:** `mg/dL = mmol/L × 38.67`
- **Triglycerides (TG):** `mg/dL = mmol/L × 88.57`
- **Creatinine:** `µmol/L = mg/dL × 88.42` (`mg/dL = µmol/L ÷ 88.42`)
- **BUN / Urea:** `BUN (mg/dL) = Urea (mmol/L) × 2.801` (`Urea mg/dL = BUN mg/dL × 2.142`)
- **Bilirubin (Total/Direct):** `µmol/L = mg/dL × 17.104`
- **Hemoglobin (Hb):** `g/dL = g/L ÷ 10`
- **HbA1c (NGSP % ↔ IFCC mmol/mol):** `IFCC = (NGSP - 2.152) ÷ 0.09148`

## Validated Equations

Show the formula inputs, intermediate units, and caveats (such as fasting status or acute illness):

1. **Estimated Average Glucose (Nathan ADAG Formula):**
   `eAG (mg/dL) = 28.7 × HbA1c(%) - 46.7` | `eAG (mmol/L) = eAG (mg/dL) ÷ 18.0182`
2. **Non-HDL Cholesterol & Lipid Ratios:**
   `Non-HDL-C = Total Cholesterol - HDL-C`; `TG/HDL ratio`; when `TG ≤ 800 mg/dL`, apply **Sampson-NIH (2020)** rather than Friedewald when triglycerides are moderately elevated (200–800 mg/dL).
3. **Race-Free eGFR (CKD-EPI 2021 Creatinine Equation):**
   Requires standardized serum creatinine `Scr` (`mg/dL`), age (years ≥ 18), and sex (`κ = 0.7`, `α = -0.241`, multiplier `1.012` for female; `κ = 0.9`, `α = -0.302` for male):
   `eGFR = 142 × min(Scr/κ, 1)^α × max(Scr/κ, 1)^(-1.200) × 0.9938^Age × sex_factor`
   Note that `uACR` (albumin-to-creatinine ratio, mg/g) complements eGFR for CKD KDIGO staging; do not apply adult CKD-EPI to pediatric or rapidly shifting acute kidney injury states.
4. **FIB-4 Liver Fibrosis Index (Ages 35–65 Optimal Window):**
   `FIB-4 = (Age × AST [U/L]) / (Platelets [10^9/L] × √ALT [U/L])`
   Interpret cautiously in patients under 35 or over 65 due to known specificity shifts.
5. **Insulin Resistance Indices (Fasting):**
   - **HOMA-IR:** `(Fasting Glucose [mg/dL] × Fasting Insulin [µIU/mL]) / 405`
   - **TyG Index:** `ln((Fasting TG [mg/dL] × Fasting Glucose [mg/dL]) / 2)`
6. **Absolute Neutrophil Count (ANC):**
   `ANC (cells/µL) = WBC (10^3/µL) × 1000 × (Neutrophils % + Bands %) / 100`

## Output Structure

When responding:
1. **Values & Units Table:** User input, SI & US converted value, and standard adult reference note (clearly labeled assay/lab-dependent).
2. **Computed Indices (If Applicable):** Equation name, exact result, inputs used, and applicability caveats.
3. **Questions for Clinician Follow-Up:** 2–3 focused questions (trend comparison against prior labs, fasting state, medications/supplements, symptoms) plus an educational-only reminder.
