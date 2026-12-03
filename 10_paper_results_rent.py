# CSCI 6201 - Fall 2026
# DMV Rental Market Analysis
# Step 10: Compare baselines and prepare results for the report

import csv
from pathlib import Path

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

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
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Fit both models on training rows only, as in the instructor example.
    models = [
        ("Training-mean baseline", DummyRegressor(strategy="mean")),
        ("Linear Regression", LinearRegression()),
    ]
    scores = []
    linear_predictions = None
    for name, model in models:
        model.fit(X_train, y_train)
        predictions = model.predict(X_test)
        mae = mean_absolute_error(y_test, predictions)
        r_squared = r2_score(y_test, predictions)
        scores.append((name, mae, r_squared))
        if name == "Linear Regression":
            linear_predictions = predictions

    # Rental-specific baseline: predict September using August unchanged.
    # It needs no training and uses the same test ZIP codes as both models.
    no_change_predictions = X_test[august].to_numpy()
    no_change_mae = mean_absolute_error(y_test, no_change_predictions)
    scores.append((
        "August unchanged baseline", no_change_mae,
        r2_score(y_test, no_change_predictions)
    ))
    linear_mae = mean_absolute_error(y_test, linear_predictions)
    difference = no_change_mae - linear_mae
    if difference > 0:
        comparison = f"Linear Regression lowers MAE by ${difference:.2f} versus August unchanged on this split."
    elif difference < 0:
        comparison = f"August unchanged lowers MAE by ${-difference:.2f} versus Linear Regression on this split."
    else:
        comparison = "Linear Regression and August unchanged have the same MAE on this split."

    results_dir = HERE / "results"
    figures_dir = HERE / "figures"
    results_dir.mkdir(exist_ok=True)
    figures_dir.mkdir(exist_ok=True)

    csv_path = results_dir / "10_rent_paper_metrics.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["model", "train_samples", "test_samples", "test_MAE", "test_R_squared"])
        for name, mae, r_squared in scores:
            writer.writerow([name, len(y_train), len(y_test), f"{mae:.4f}", f"{r_squared:.4f}"])

    # Each point is one test ZIP. The diagonal represents perfect prediction.
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.scatter(y_test, linear_predictions, alpha=0.7)
    lower = min(y_test.min(), linear_predictions.min())
    upper = max(y_test.max(), linear_predictions.max())
    ax.plot([lower, upper], [lower, upper], "k--", label="Perfect prediction")
    ax.set_xlabel("Actual September 2026 rent ($)")
    ax.set_ylabel("Predicted September 2026 rent ($)")
    ax.set_title("DMV Linear Regression: test predictions")
    ax.legend()
    fig.tight_layout()
    figure_path = figures_dir / "10_rent_actual_vs_predicted.png"
    fig.savefig(figure_path, dpi=200)
    plt.close(fig)

    lines = [
        "DMV RENTAL MARKET ANALYSIS: RESULTS NOTES",
        f"Dataset: Zillow ZORI; {len(dmv)} DMV ZIPs with August and September 2026 rent.",
        "Task: predict September rent from August rent (regression).",
        "Split: 80% train / 20% test across ZIP codes; random_state=42.",
        f"Train/test counts: {len(y_train)}/{len(y_test)}.",
        "Training-mean baseline: predict the mean September rent from TRAINING ZIPs for every test ZIP.",
        "Linear Regression: learn the relationship between August and September rent from training ZIPs.",
        "August unchanged baseline: use each test ZIP's August rent directly; no fitting required.",
        "CSV train_samples records the common split size, including for the baseline that needs no fitting.",
        *[f"{name}: test MAE=${mae:.4f}; test R-squared={r_squared:.4f}"
          for name, mae, r_squared in scores],
        comparison,
        "MAE: average absolute prediction error in dollars; smaller is better.",
        "R-squared: fit relative to a test-set mean reference; 1 is perfect, and negative values are possible.",
        "Figure: points near the diagonal have smaller errors; points above it indicate overprediction.",
        "Results table: results/10_rent_paper_metrics.csv",
        "Figure: figures/10_rent_actual_vs_predicted.png",
        "Limitations: one random ZIP split and one pair of months; this does not test later-month forecasts.",
        "Next steps: investigate large errors and repeat the comparison on later months.",
        "ZORI represents typical ZIP-level rents, not apartment listings or availability.",
    ]
    txt_path = results_dir / "10_rent_paper_notes.txt"
    txt_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    print(f"\nSaved: {csv_path}\nSaved: {figure_path}\nSaved: {txt_path}")


if __name__ == "__main__":
    main()
