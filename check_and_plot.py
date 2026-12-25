"""Recalculates the main results from the raw data, compares them with the workbook, and draws the charts.

Run: pip install -r requirements.txt, then python check_and_plot.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from openpyxl import load_workbook

HERE = Path(__file__).parent
WORKBOOK = HERE / "ai-supercomputers.xlsx"
COST = "Hardware Cost"
BILLION = 1e9
BLUE, GREY = "#2563eb", "#cbd5e1"

data = pd.read_csv(HERE / "data" / "gpu_clusters.csv")
data["Year"] = pd.to_datetime(data["First Operational Date"], errors="coerce").dt.year

# A newer stage can include the cost of the older one, so totals use only stages that were not superseded.
current = data[data["Superseded by"].isna()]
total = current[COST].sum()

by_country = current.groupby("Country")[COST].sum().sort_values(ascending=False) / BILLION
by_year = current.groupby("Year")[COST].sum() / BILLION
by_sector = current.groupby("Sector")[COST].sum()
by_supplier = current.groupby("GPU Supplier (primary)")[COST].sum().sort_values(ascending=False)


def compare_with_workbook():
    """The workbook does the same work with Excel formulas; both must agree."""
    book = load_workbook(WORKBOOK, data_only=True)
    charts, statistics, pivot = book["Charts"], book["Statistics"], book["Pivot"]
    checks = {
        "Total cost of current stages": (total, statistics["C9"].value),
        "Average cost": (data[COST].mean(), statistics["C4"].value),
        "Systems with a known cost": (data[COST].count(), statistics["C7"].value),
        "Pivot table total": (total, pivot["F24"].value),
        "Private sector": (by_sector["Private"], pivot["B24"].value),
    }
    for row in range(5, 11):
        country = charts.cell(row, 1).value
        checks[f"Cost in {country}"] = (by_country[country], charts.cell(row, 2).value)
    for row in range(15, 22):
        year = charts.cell(row, 1).value
        checks[f"Cost in {year}"] = (by_year[year], charts.cell(row, 2).value)
    for name, (expected, found) in checks.items():
        if abs(expected - found) > 1e-6 * abs(expected):
            raise SystemExit(f"{name}: raw data gives {expected}, the workbook has {found}")
    print(f"{len(checks)} workbook results match the raw data.")


def clean_axes(axes, title):
    axes.set_title(title, loc="left", fontsize=13, fontweight="bold", pad=14)
    axes.spines[["top", "right", "left"]].set_visible(False)
    axes.tick_params(length=0)


def plot_countries():
    top = by_country.head(6)[::-1]
    figure, axes = plt.subplots(figsize=(8, 3.8))
    bars = axes.barh(top.index, top.values, color=[GREY] * 5 + [BLUE], height=0.65)
    axes.bar_label(bars, fmt="%.2f", padding=5)
    axes.set_xticks([])
    axes.spines["bottom"].set_visible(False)
    clean_axes(axes, "The United States has 71% of the known cost")
    axes.set_xlabel("Hardware cost of current stages, billion USD", loc="left", color="#64748b")
    figure.savefig(HERE / "images" / "cost_by_country.png", dpi=160, bbox_inches="tight")


def plot_years():
    years = by_year.loc[2018:2024]
    figure, axes = plt.subplots(figsize=(8, 3.8))
    bars = axes.bar(years.index.astype(int).astype(str), years.values, color=[GREY] * 6 + [BLUE], width=0.65)
    axes.bar_label(bars, fmt="%.2f", padding=4)
    axes.set_yticks([])
    clean_axes(axes, "Systems started in 2024 cost four times as much as those from 2023")
    axes.set_xlabel("Start year. Hardware cost of current stages, billion USD", loc="left", color="#64748b")
    figure.savefig(HERE / "images" / "cost_by_year.png", dpi=160, bbox_inches="tight")


compare_with_workbook()
print(f"Total cost: {total / BILLION:.2f} billion USD")
print(f"United States: {by_country['United States of America'] * BILLION / total:.1%}")
print(f"2024 compared with 2023: {by_year[2024] / by_year[2023]:.1f} times")
print(f"Private sector: {by_sector['Private'] / total:.1%}")
print(f"NVIDIA chips: {by_supplier['NVIDIA'] / total:.1%}")
(HERE / "images").mkdir(exist_ok=True)
plot_countries()
plot_years()
