# CSCI 6201 - Fall 2026
# DMV Rental Market Analysis
# Step 9: Read the Step 8 CSV and write a regression report

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
INPUT = HERE / "results" / "08_rent_predictions.csv"
OUTPUT = HERE / "results" / "09_rent_project_report.txt"


def main():
    if not INPUT.exists():
        print("First run: python 08_evaluate_rent.py")
        return

    with INPUT.open("r", newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    if not rows:
        print("The CSV has no prediction rows.")
        return

    # CSV values are text, so convert rental values to numbers.
    actual = [float(row["actual"]) for row in rows]
    predicted = [float(row["predicted"]) for row in rows]
    absolute_errors = [abs(a - p) for a, p in zip(actual, predicted)]
    mae = sum(absolute_errors) / len(rows)

    # Calculate R-squared from the saved predictions.
    actual_mean = sum(actual) / len(actual)
    sum_squared_errors = sum((a - p) ** 2 for a, p in zip(actual, predicted))
    total_variation = sum((a - actual_mean) ** 2 for a in actual)
    r_squared = 1 - sum_squared_errors / total_variation if total_variation else float("nan")

    largest = max(range(len(rows)), key=lambda i: absolute_errors[i])
    lines = [
        "DMV Rental Market Analysis: Progress Report",
        "Research question: How well does August rent predict September rent for held-out DMV ZIP codes?",
        "Dataset: Zillow Observed Rent Index (ZORI), Washington metro ZIP codes in DC, VA and MD.",
        "Step 8 setup: August 2026 rent as input; September 2026 rent as target.",
        "Model: Linear Regression; 80/20 split across ZIP codes; random_state=42.",
        f"Held-out test examples: {len(rows)}",
        f"Mean absolute error (MAE): ${mae:.2f}",
        f"R-squared: {r_squared:.3f}",
        f"Largest absolute error: ${absolute_errors[largest]:.2f} (ZIP {rows[largest]['zip_code']})",
        f"For that ZIP: actual ${actual[largest]:.2f}; predicted ${predicted[largest]:.2f}.",
        "Evidence: results/08_rent_predictions.csv and figures/08_rent_residuals.png",
        "Interpretation: MAE is the average absolute error across all test ZIP codes.",
        "A positive residual (actual minus predicted) means the model predicted too low; a negative residual means too high.",
        "Limitations: one random ZIP split and one pair of months. This does not test forecasts for later months.",
        "Adjacent months can have similar rents. A high R-squared alone does not prove the model beats a no-change prediction.",
        "Next steps: inspect high-error ZIP codes, compare with using August rent unchanged, and test later months.",
        "ZORI represents typical ZIP-level rents, not individual apartment listings or availability.",
    ]
    report = "\n".join(lines) + "\n"
    OUTPUT.parent.mkdir(exist_ok=True)
    OUTPUT.write_text(report, encoding="utf-8")
    print(report)
    print(f"Saved report: {OUTPUT}")


if __name__ == "__main__":
    main()
