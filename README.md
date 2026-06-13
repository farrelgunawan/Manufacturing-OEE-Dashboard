# Manufacturing OEE Analytics Dashboard

> **Portfolio Project** — Data Analyst | Manufacturing Analytics

## Project Overview

This project simulates a real-world manufacturing analytics scenario based on production data from a melamine tableware manufacturing plant. The goal is to demonstrate end-to-end data analyst skills: data generation, cleaning, analysis, and interactive dashboard development.

The dataset simulates a **Six Sigma DMAIC improvement project** where a targeted intervention in October 2024 resulted in measurable production improvements.

---

## Key Results (Before vs After Intervention)

| Metric | Before | After | Change |
|---|---|---|---|
| OEE | ~63% | ~73% | **+10pp** |
| Defect Rate | ~17% | ~11% | **-6pp** |
| Avg Downtime | ~45 min/shift | ~38 min/shift | **-10%** |
| Daily Output | ~1,200 units/line | ~1,450 units/line | **+20%** |

---

## Dashboard Preview

![Dashboard Preview](output/dashboard_preview.png)

> **[View Interactive Dashboard](output/oee_dashboard.html)**

---

## Project Structure

```
 manufacturing-oee-dashboard/
 ├── data/
 │   └── manufacturing_data.csv     # Simulated production dataset
 ├── output/
 │   ├── oee_dashboard.html         # Interactive Plotly dashboard
 │   └── dashboard_preview.png      # Static preview
 ├── generate_data.py               # Data simulation script
 ├── dashboard.py                   # Dashboard build script
 └── README.md
```

---

## Dataset Description

Simulated daily production records across:
- **5 production lines** (Line 1–5)
- **2 shifts** (Shift 1, Shift 2)
- **365 days** (Jan–Dec 2024)
- **3,650 total records**

### Features

| Column | Description |
|---|---|
| `date` | Production date |
| `shift` | Shift 1 or Shift 2 |
| `line` | Production line |
| `planned_time` | Planned production time (min) |
| `downtime_min` | Actual downtime (min) |
| `output` | Total units produced |
| `good_units` | Units passing quality check |
| `defect_rate` | Defect rate (%) |
| `defect_type` | Primary defect type |
| `downtime_cause` | Root cause of downtime |
| `availability` | OEE Availability component |
| `performance` | OEE Performance component |
| `quality` | OEE Quality component |
| `oee` | Overall Equipment Effectiveness |

---

## Dashboard Sections

1. **Monthly OEE Trend** — Track OEE over time with intervention marker
2. **OEE Components** — Availability, Performance, Quality breakdown
3. **Production Output** — Monthly total output with before/after highlight
4. **Before vs After KPIs** — Side-by-side comparison post-intervention
5. **Downtime by Cause** — Pareto-style breakdown of downtime causes
6. **Defect Type Distribution** — Donut chart of defect categories
7. **OEE by Production Line** — Line-level performance comparison
8. **Shift Performance Comparison** — Shift 1 vs Shift 2 across KPIs
9. **Monthly Defect Rate Trend** — Defect rate improvement over time
10. **Downtime Trend by Shift** — Per-shift downtime tracking
11. **Availability vs Performance Scatter** — Correlation analysis
12. **Good Units vs Total Output** — Quality yield visualization

---

## Tech Stack

| Tool | Usage |
|---|---|
| **Python** | Data generation, cleaning, analysis |
| **Pandas** | Data manipulation and aggregation |
| **NumPy** | Statistical simulation |
| **Plotly** | Interactive dashboard |

---

## How to Run

```bash
# Install dependencies
pip install pandas numpy plotly kaleido

# Generate dataset
python generate_data.py

# Build dashboard
python dashboard.py

# Open dashboard
open output/oee_dashboard.html
```

---

## About

Built by **Farrel Gunawan** 
Data Analyst | Manufacturing Analytics | SQL · Python · Power BI · Tableau 
[LinkedIn](https://linkedin.com/in/farrelgunawan) · [Portfolio](https://farrelgunawan.github.io/portfolio)
