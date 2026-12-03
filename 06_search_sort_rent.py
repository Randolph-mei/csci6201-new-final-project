# CSCI 6201 - Fall 2026
# DMV Rental Market Analysis
# Step 6: Search and sort rental values

from pathlib import Path
import pandas as pd


def main():
    data = Path(__file__).resolve().parent / "data"
    zillow = pd.read_csv(
        data / "Zip_zori_uc_sfrcondomfr_sm_month.csv",
        dtype={"RegionName": str}
    )

    dmv = zillow[
        (zillow["Metro"] == "Washington-Arlington-Alexandria, DC-VA-MD-WV") &
        (zillow["State"].isin(["DC", "VA", "MD"]))
    ]

    latest_date = "2026-09-30"
    rents = dmv[latest_date].dropna().tolist()
    threshold = 3000

    if not rents:
        print("No DMV rental values available for September 2026.")
        return

    # Linear search: examine each rental value once.
    matches = []
    for index, value in enumerate(rents):
        if value > threshold:
            matches.append(index)

    sorted_rents = sorted(rents)
    print(f"Records with rent > ${threshold}: {len(matches)}")
    print("First five matching positions (0-based rent list):", matches[:5])
    print("Five lowest rents:", [round(value, 2) for value in sorted_rents[:5]])
    print("Five highest rents:", [round(value, 2) for value in sorted_rents[-5:]])
    print(f"Minimum: ${min(rents):,.2f}; maximum: ${max(rents):,.2f}")
    print("These are ZIP-level Zillow rental indices, not apartment listings.")


if __name__ == "__main__":
    main()
