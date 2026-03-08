import csv
from pathlib import Path
import pandas as pd

PRICE_COLUMNS = ["product", "website", "url", "price", "date"]


def clean_price_series(series: pd.Series) -> pd.Series:
    cleaned = (
        series.astype(str)
        .str.replace(",", "", regex=False)
        .str.replace(r"[^\d.\-]", "", regex=True)
    )
    return pd.to_numeric(cleaned, errors="coerce")


def load_price_history(path: str = "data/price_history.csv") -> pd.DataFrame:
    csv_path = Path(path)
    if not csv_path.exists():
        return pd.DataFrame(columns=PRICE_COLUMNS)

    rows = []
    with csv_path.open("r", newline="", encoding="utf-8", errors="ignore") as file:
        reader = csv.reader(file)
        for row in reader:
            if not row:
                continue

            # Skip either old 4-column or new 5-column header rows.
            lower = [cell.strip().lower() for cell in row]
            if lower == ["product", "website", "price", "date"]:
                continue
            if lower == PRICE_COLUMNS:
                continue

            if len(row) >= 5:
                product, website, url, price, date = row[:5]
            elif len(row) == 4:
                product, website, price, date = row
                url = pd.NA
            else:
                continue

            rows.append(
                {
                    "product": product,
                    "website": website,
                    "url": url,
                    "price": price,
                    "date": date,
                }
            )

    return pd.DataFrame(rows, columns=PRICE_COLUMNS)
