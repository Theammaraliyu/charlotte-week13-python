"""Week 13 Class 5 independent assessment. Finish TODOs without copying solutions.

Sample:
python code/assessment_starter.py --input data/synthetic_well_daily.csv --output-dir outputs
"""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # create files without a display
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

REQUIRED = {"date", "well_id", "oil_rate_bpd", "pressure_psi", "downtime_hours"}


def load_and_clean(input_file: Path) -> pd.DataFrame:
    """Return a clean, chronologically sorted DataFrame; preserve missing pressures."""
    # TODO 1: pd.read_csv(input_file). Use clear error for missing
    if not input_file.exists():
        raise FileNotFoundError(f"File not found: {input_file}")

    df = pd.read_csv(input_file)

    # TODO 2: detect missing REQUIRED columns; raise ValueError identifying them.

    missing_columns = REQUIRED - set(df.columns)

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    # TODO 3: convert 'date' to datetime; reject invalid dates.

    df["date"] = pd.to_datetime(df["date"], errors="raise")

    if df["date"].isna().any():
        raise ValueError("The date column contains missing dates.")

    # TODO 4: convert three numeric measurement columns using pd.to_numeric.
    
    df["oil_rate_bpd"] = pd.to_numeric(df["oil_rate_bpd"], errors="raise")
    df["pressure_psi"] = pd.to_numeric(df["pressure_psi"], errors="raise")
    df["downtime_hours"] = pd.to_numeric(df["downtime_hours"], errors="raise")
    
    # TODO 5: handle missing pressure values honestly; validate oil rate and downtime.
    
    if (df["oil_rate_bpd"].dropna() < 0).any():
        raise ValueError("Oil rate cannot be negative.")

    if (df["downtime_hours"].dropna() < 0).any():
        raise ValueError("Downtime hours cannot be negative.")
    
    # TODO 6: sort by date and well_id, returning a new DataFrame.

    df = df.sort_values(["date", "well_id"])
    df = df.reset_index(drop=True)

    return df.copy()
    raise NotImplementedError("Implement load_and_clean")


def make_dashboard(df: pd.DataFrame, output_dir: Path) -> tuple[Path, Path]:
    """Create and save a 2x2 chart to PNG and PDF; return both paths."""
    # TODO 7: create output directory and 2x2 subplots.

    output_dir.mkdir(parents=True, exist_ok=True)

    fig, axes = plt.subplots(2, 2, figsize=(12, 8))

    # TODO 8: plot oil_rate_bpd trend by well (time series).

    sns.lineplot(data=df, x="date", y="oil_rate_bpd", hue="well_id", ax=axes[0, 0])

    axes[0, 0].set_title("Oil Production by Well")
    axes[0, 0].set_xlabel("Date")
    axes[0, 0].set_ylabel("Oil Rate (bpd)")

    # TODO 9: plot pressure_psi trend by well on log y-axis (ignore NaN readings).
    
    pressure_data = df.dropna(subset=["pressure_psi"])
    pressure_data = pressure_data[pressure_data["pressure_psi"] > 0]

    sns.lineplot(data=pressure_data, x="date", y="pressure_psi", hue="well_id", ax=axes[0, 1])

    axes[0, 1].set_title("Pressure by Well")
    axes[0, 1].set_xlabel("Date")
    axes[0, 1].set_ylabel("Pressure (psi)")
    axes[0, 1].set_yscale("log")
        
    # TODO 10: chart downtime sum per well, with readable units.

    downtime_data = df.groupby("well_id", as_index=False)["downtime_hours"].sum()

    sns.barplot(data=downtime_data, x="well_id", y="downtime_hours", ax=axes[1, 0])

    axes[1, 0].set_title("Total Downtime by Well")
    axes[1, 0].set_xlabel("Well ID")
    axes[1, 0].set_ylabel("Downtime (hours)")

    # TODO 11: heatmap of 3-column numeric correlation matrix.

    correlation = df[["oil_rate_bpd", "pressure_psi", "downtime_hours"]].corr()

    sns.heatmap(correlation, annot=True, vmin=-1, vmax=1, ax=axes[1, 1])

    axes[1, 1].set_title("Measurement Correlation")

    # TODO 12: add titles, axis units, date labels and SYNTHETIC heading.

    fig.suptitle("SYNTHETIC WELL OPERATIONS DASHBOARD")

    fig.autofmt_xdate()

    fig.tight_layout()


    # TODO 13: save well_health_dashboard.png/.pdf and close figure.

    png_file = output_dir / "well_health_dashboard.png"
    pdf_file = output_dir / "well_health_dashboard.pdf"

    fig.savefig(png_file, dpi=180, bbox_inches="tight")
    fig.savefig(pdf_file, bbox_inches="tight")

    plt.close(fig)

    return png_file, pdf_file
    raise NotImplementedError("Implement make_dashboard")


def main() -> None:
    parser = argparse.ArgumentParser(description="Synthetic well operations dashboard")
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    df = load_and_clean(args.input)
    files = make_dashboard(df, args.output_dir)
    print("Saved:", *files)


if __name__ == "__main__":
    main()
