# CSCI 6201 - Fall 2026
# DMV Rental Market Analysis
# Step 8: Save prediction errors to CSV and plot residuals
# Reference: https://github.com/xqu/csci6201-f26-examples/blob/main/diabetes_regression/08_evaluate_diabetes.py

import csv
from pathlib import Path

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

HERE = Path(__file__).resolve().parent


def main():
    zillow = pd.read_csv(
        HERE / "data" / "Zip_zori_uc_sfrcondomfr_sm_month.csv",
        dtype={"RegionName": str}
    )
    dmv = zillow[
        (zillow["Metro"] == "Washington-Arlington-Alexandria, DC-VA-MD-WV") &
        (zillow["State"].isin(["DC", "VA", "MD"]))
    ].copy()

    august = "2026-08-31"
    september = "2026-09-30"
    dmv = dmv.dropna(subset=[august, september])
    X = dmv[[august]]
    y = dmv[september]
    zip_codes = dmv["RegionName"]

    # Split ZIP codes with the data so each prediction keeps its ZIP code.
    X_train, X_test, y_train, y_test, _, test_zips = train_test_split(
        X, y, zip_codes, test_size=0.2, random_state=42
    )
    model = LinearRegression()
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    errors = y_test - predictions  # Residual = actual minus predicted.

    output = HERE / "results"
    figures = HERE / "figures"
    output.mkdir(exist_ok=True)
    figures.mkdir(exist_ok=True)

    csv_path = output / "08_rent_predictions.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["zip_code", "actual", "predicted", "residual", "absolute_error"])
        for zip_code, actual, predicted, residual in zip(test_zips, y_test, predictions, errors):
            writer.writerow([
                zip_code, f"{actual:.6f}", f"{predicted:.6f}",
                f"{residual:.6f}", f"{abs(residual):.6f}"
            ])

    print(f"DMV held-out test examples: {len(y_test)}")
    print(f"Mean absolute error (MAE): ${mean_absolute_error(y_test, predictions):.2f}")
    print(f"R-squared: {r2_score(y_test, predictions):.3f}")
    print(f"Saved CSV: {csv_path}")

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.scatter(predictions, errors, alpha=0.7)
    ax.axhline(0, linestyle="--", color="black", linewidth=1)
    ax.set_xlabel("Predicted September 2026 rent ($)")
    ax.set_ylabel("Residual: actual - predicted ($)")
    ax.set_title("DMV Linear Regression: residuals")
    fig.tight_layout()
    chart_path = figures / "08_rent_residuals.png"
    fig.savefig(chart_path, dpi=150)
    plt.close(fig)
    print(f"Saved figure: {chart_path}")
    print("Try it: which test ZIP code has the largest absolute error?")
    print("These are ZIP-level Zillow rental indices, not apartment listings.")


if __name__ == "__main__":
    main()
