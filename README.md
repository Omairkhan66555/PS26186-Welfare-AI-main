# PS 26186 — Internal Screening Edition

## Purpose
A compact, presentation-ready prototype for demonstrating the PS 26186 concept in 2–3 minutes.

## Recommended judge demo
1. Open **Assessment**.
2. Click **Analyze Welfare Risk** with the pre-filled fictional P-1042 scenario.
3. Point to:
   - AI Welfare Risk
   - Affective Computing Signal
   - Human Review
4. Open **Explainability** and show the top contributing indicators.
5. Open **What-if** and reduce workload/stress/fatigue or improve sleep; show the risk changing.
6. Open **Unit Dashboard** and explain aggregate commander visibility.

## Enhanced Unit Dashboard
The Unit Dashboard now includes:
- Executive population KPIs
- Average AI welfare risk
- Stress, fatigue, workload and sleep indicators
- Unit risk comparison
- Elevated-risk concentration by unit
- Population welfare-risk drivers
- Workload vs risk scatter plot
- Top 3 welfare attention priorities
- Detailed unit summary table
- Privacy-aware human review messaging

## What the prototype demonstrates
- HR / workload indicators
- Voluntary wellness information
- Affective-computing text signal
- ML-based welfare-risk estimation
- Explainability
- Welfare recommendation
- Human-in-the-loop decision support
- Privacy-aware aggregate commander view

## Important wording for judges
"This is an early-warning welfare decision-support prototype. It does not diagnose mental illness and does not make disciplinary decisions."

## Quick start on Windows
Double-click `run_demo.bat`.

Manual:
```bat
py -m pip install -r requirements.txt
py -m streamlit run app.py
```

If Python 3.14 causes package compatibility problems, use Python 3.12 or 3.13.

## Technology
Python, Streamlit, Pandas, NumPy, scikit-learn Random Forest, Matplotlib.

## Data
The included dataset contains **800 synthetic personnel records** across **8 synthetic units**.
Each row now has:
- `personnel_id` — e.g. P-0001, P-0002
- `unit_id` — e.g. UNIT-01
- workload/deployment/wellness indicators
- synthetic risk score and risk label

The application selects a Personnel ID and retrieves that record from the dataset before running the live assessment.

Recommended demo:
- **P-0002** → Elevated scenario
- **P-0003** → Low scenario
- **P-0001** → Moderate scenario

All records are synthetic; no real personnel data is included.
