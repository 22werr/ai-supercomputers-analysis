# The supercomputers behind AI, 2010–2025

Who has the machines that train AI, and what did they cost? I took a public dataset of 482 AI supercomputers and worked through it in Excel. A short Python script then recalculates the results from the raw data.

![Cost by country: the United States has 27.03 billion USD, China 2.16](images/cost_by_country.png)

![Cost by start year: 5.41 billion USD in 2023 and 21.89 in 2024](images/cost_by_year.png)

## Main results

The United States has 71% of the known cost: 27.03 of 38.24 billion USD. China is second, with only 2.16 billion.

Systems started in 2023 cost 5.41 billion USD in total. The ones started in 2024 cost 21.89 billion, about four times as much.

82% of the cost is in the private sector, and systems worth 81% of it run mainly on NVIDIA chips.

All of this is about the dataset, which doesn't cover the whole market. See [Limits](#limits).

## What is in the workbook

[ai-supercomputers.xlsx](ai-supercomputers.xlsx) starts with the raw data and ends with the results, one sheet per step:

| Sheet | What it does |
| --- | --- |
| Data | Raw data, unchanged |
| Systems | The columns used, plus cost in RON, share of total, stage and start year |
| Sort and filter | Two-level sorting and an advanced filter: private systems over 500 million USD |
| Formatting | Data bars, a color scale and a rule that marks uncertain systems |
| Charts | Cost by country and by year, with `SUMIFS` |
| Statistics | `AVERAGE`, `COUNTIF`, `SUMIF`, `DSUM`, `DAVERAGE` |
| Lookup and loan | `VLOOKUP`, and a loan payment with `PMT` |
| Functions | `ROUND`, `IF`, `UPPER`, `YEAR`: for example, the cost of one chip |
| What-if | Goal Seek, Solver and scenarios |
| Pivot | Cost by year and sector, and consolidation of three years |
| Subtotals | Cost per chip supplier, with data validation |

The Solver sheet answers a shopping question. You have 1 billion USD and ten real systems from 2024: which ones get you the most chips? Three of them, with 34,672 chips for 941.5 million USD.

## How I handled the data

Some systems were built in stages, and each stage has its own row. 30 of those rows are older stages that a newer one replaced. The newer cost can already include the older one, so the totals count only the 452 current stages.

98 systems have no cost in the source. I left those cells empty instead of guessing, which leaves 384 with a known cost.

190 systems from China and Hong Kong are anonymous, with rounded values. Some rows look identical. I couldn't find anything that says they are duplicates, so I kept them.

## Check the results

The script reads the raw CSV, compares 18 results with the workbook and draws the two charts above.

```bash
pip install -r requirements.txt
python check_and_plot.py
```

## Limits

Most of the costs are estimates made by the source. Published prices are rare.

The source says the dataset covers 10–20% of the world's capacity, and it stops in July 2025. The year is when a system started running. It may have been paid for earlier.

The interest rate, loan term and budget in the loan and what-if sheets are my assumptions, for practice.

## Sources

- Epoch AI, [Data on GPU Clusters](https://epoch.ai/data/gpu-clusters), Creative Commons Attribution, downloaded on 24 December 2026. The file in `data/` is unchanged.
- National Bank of Romania, [USD/RON exchange rate](https://curs.bnr.ro/nbrfxrates.xml) of 24 December 2026.
