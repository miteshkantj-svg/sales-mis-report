# Sales MIS Report: Target vs Achievement (Python)

A monthly MIS report for an automotive parts distributor (tyres, batteries, lubricants, accessories) across 5 regions of Madhya Pradesh for FY 2024-25. The report answers the questions a sales head asks every month: are we on target, which region and product is lagging, and where should we act.

**Tools:** Python · pandas · Group-by / pivot analysis · Month-on-month growth · Exception reporting

> The dataset is a sample dataset I built to practise the kind of MIS reporting I did in operations roles. It contains no real company data.

---

## Dataset

`monthly_sales.csv`: 240 rows (12 months × 5 regions × 4 categories)

| Column | Description |
|---|---|
| month | Month (Apr 2024 to Mar 2025) |
| region | Bhopal, Indore, Jabalpur, Gwalior, Ujjain |
| category | Tyres, Batteries, Lubricants, Accessories |
| units_sold | Units sold in the month |
| discount_pct | Average discount given |
| revenue_inr | Net revenue after discount |
| target_inr | Monthly revenue target |

Code: [`sales_mis_report.py`](sales_mis_report.py)

---

## Summary (FY 2024-25)

| Revenue | Target | Achievement | Units sold | Avg discount |
|:---:|:---:|:---:|:---:|:---:|
| **₹496.2 lakh** | ₹499.3 lakh | **99.4%** | 41,327 | 6.0% |

## Findings

### 1. Slow first half, strong second half

```mermaid
%%{init: {"themeVariables": {"xyChart": {"plotColorPalette": "#2563eb"}}}}%%
xychart-beta
    title "Monthly revenue (Rs lakh)"
    x-axis [Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec, Jan, Feb, Mar]
    y-axis "Rs lakh" 0 --> 60
    bar [38.5, 41.4, 33.1, 27.5, 31.3, 37.2, 54.0, 56.1, 42.2, 42.3, 39.7, 52.9]
```

| Quarter | Revenue (₹ lakh) |
|---|---:|
| Q1 (Apr–Jun) | 112.9 |
| Q2 (Jul–Sep) | 96.1 |
| Q3 (Oct–Dec) | 152.3 |
| Q4 (Jan–Mar) | 134.9 |

The monsoon months (Jun–Aug) were below target every month (as low as 87.8% in July). The festive season (Oct–Nov) and year-end (Mar) pushed achievement above 100%, recovering the year to 99.4%.

### 2. Region performance

| Region | Revenue (₹ lakh) | Share | Achievement |
|---|---:|---:|---:|
| Indore | 143.8 | 29.0% | 99.2% |
| Bhopal | 129.0 | 26.0% | 100.1% |
| Jabalpur | 83.9 | 16.9% | **97.7%** |
| Gwalior | 80.9 | 16.3% | 100.5% |
| Ujjain | 58.5 | 11.8% | 99.1% |

Indore and Bhopal bring in 55% of revenue. Jabalpur is the only region clearly behind target.

### 3. Category mix

```mermaid
%%{init: {"theme": "base", "themeVariables": {"pie1": "#2563eb", "pie2": "#16a34a", "pie3": "#f59e0b", "pie4": "#9333ea", "pieStrokeColor": "#ffffff", "pieSectionTextColor": "#ffffff"}}}%%
pie title Revenue share by category
    "Tyres" : 43.0
    "Batteries" : 24.9
    "Lubricants" : 19.2
    "Accessories" : 12.9
```

Tyres are 43% of revenue from only 13% of units. Lubricants and accessories move high volume at low value.

### 4. Exception report (months below 85% of target)

| Region | Category | Months below 85% |
|---|---|---:|
| Jabalpur | Tyres | 3 |
| Ujjain | Batteries | 3 |
| Gwalior | Lubricants | 2 |
| Gwalior | Tyres | 2 |
| Bhopal | Accessories | 2 |

Jabalpur tyres missed target badly in Jul–Sep, which explains most of Jabalpur's gap.

### 5. Higher discounts did not help

| Discount band | Avg achievement |
|---|---:|
| 0–4% | 100.7% |
| 4–8% | 99.3% |
| 8%+ | **94.0%** |

Months with the deepest discounts had the lowest achievement, so discounts were being given without bringing extra sales.

---

## Recommendations

1. **Jabalpur tyres:** review the dealer network and stock availability for Jul–Sep before next monsoon.
2. **Monsoon plan:** shift targets toward batteries and lubricants in Jun–Aug, when tyre demand drops.
3. **Discount control:** cap discounts at 8% without manager approval, since higher discounts did not improve results.
4. **Festive stocking:** build tyre stock by September to fully capture the Oct–Nov peak.

## How to run

```bash
pip install pandas
python sales_mis_report.py
```

---

**Author:** Mitesh Kant Jha · [LinkedIn](https://www.linkedin.com/in/mitesh-kant-jha-8131261b8)
