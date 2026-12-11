# Week 13 Class 5 – Chart Findings

**Student:** Ammar Aliyu Muhammad  
**Repository:** Charlotte Week 13 Python  
**Pull Request:** https://github.com/Theammaraliyu/charlotte-week13-python/pull/1  
**Dataset:** `synthetic_well_daily.csv` (fictional training data)

## Observation 1 – Oil Production

The oil production chart shows a general downward trend for both wells. WELL-NORTH starts at approximately 800 bpd and ends around 580 bpd. WELL-SOUTH starts around 590 bpd and ends around 430 bpd. WELL-SOUTH also experiences a noticeable drop to approximately 325 bpd.

## Observation 2 – Pressure

The pressure chart shows a downward trend in both wells. WELL-NORTH decreases from approximately 3,300 psi to 2,950 psi, while WELL-SOUTH decreases from approximately 2,900 psi to 2,550 psi. The correlation heatmap shows a positive correlation of 0.87 between oil rate and pressure.

## Limitation

The dataset is synthetic and does not represent actual oil production operations. The dashboard cannot establish real operational causes or prove actual production losses. The downtime values are simulated and must not be treated as audited Non-Productive Time (NPT).

## Explain My Code

I implemented the data loading, cleaning and dashboard generation functions. The script checks that the input file exists, validates the required columns, converts dates and measurements, and sorts the records. I used line charts for production and pressure trends, a bar chart for downtime and a heatmap for correlations.

## Reproduce

**Command used:**

`python code/assessment_starter.py --input data/synthetic_well_daily.csv --output-dir outputs`

**Output files:**
- `outputs/well_health_dashboard.png`
- `outputs/well_health_dashboard.pdf`

**Public tests:** 3 passed.

## Support and AI Disclosure

I consulted the supplied assessment instructions and Python documentation. I also received AI assistance with understanding the requirements, drafting and troubleshooting code, and interpreting the dashboard. I ran the program and public tests locally.