from serpapi import GoogleSearch
import pandas as pd
import datetime
from pathlib import Path
from config import SERP_API_KEY
from price_utils import PRICE_COLUMNS, load_price_history

def get_prices(product):

    params = {
        "engine": "google_shopping",
        "q": product,
        "api_key": SERP_API_KEY
    }

    search = GoogleSearch(params)
    results = search.get_dict()

    data = []

    if "shopping_results" in results:
        for item in results["shopping_results"][:5]:

            title = item.get("title","product")
            price = item.get("price","0")
            website = item.get("source","Unknown")
            url = item.get("link") or item.get("product_link") or ""

            data.append({
                "product": title,
                "website": website,
                "url": url,
                "price": price,
                "date": datetime.date.today()
            })

    df = pd.DataFrame(data, columns=PRICE_COLUMNS)

    if df.empty:
        return df

    csv_path = Path("data/price_history.csv")
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    history_df = load_price_history(str(csv_path))
    combined_df = pd.concat([history_df, df], ignore_index=True)
    combined_df.to_csv(csv_path, index=False)

    return df
