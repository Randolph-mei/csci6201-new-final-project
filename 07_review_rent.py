# CSCI 6201 - Fall 2026
# DMV Rental Market Analysis
# Step 7: Review prediction errors from the Step 4 model

from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error


def main():
    # Load the same data and select the same DMV ZIP codes.
    data = Path(__file__).resolve().parent / "data"
    zillow = pd.read_csv(
        data / "Zip_zori_uc_sfrcondomfr_sm_month.csv",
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

    # Keep the Step 4 split and model settings for the same baseline.
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    model = LinearRegression()
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    print("Five held-out DMV examples (not training examples):")
    for actual, predicted in zip(y_test.iloc[:5], predictions[:5]):
        error = abs(actual - predicted)
        print(f"Actual: ${actual:,.2f} Predicted: ${predicted:,.2f} "
              f"Absolute error: ${error:,.2f}")
    print(f"Test mean absolute error (MAE): ${mean_absolute_error(y_test, predictions):,.2f}")
    print("These are September 2026 ZIP-level Zillow rental indices, not apartment listings.")


if __name__ == "__main__":
    main()
