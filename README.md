# Smart Buy - Product Price Prediction Agent

A Streamlit app that:
- fetches product prices from Google Shopping via SerpApi,
- stores price history in CSV,
- compares current offers,
- predicts the next price using a simple linear regression model,
- suggests whether to buy now or wait.

## Features

- Live product search with top shopping results
- Price comparison table with buy links
- Price trend chart
- Basic next-step price prediction
- Cheapest seller detection
- Persistent history in `data/price_history.csv`

## Project Structure

```text
price_prediction_agent/
|- app.py                # Streamlit UI
|- collect_prices.py     # Fetch + save prices from SerpApi
|- prediction_model.py   # Linear regression prediction
|- analysis.py           # Cheapest price finder
|- price_utils.py        # CSV loading + price cleaning helpers
|- config.py             # SerpApi key (current setup)
|- data/
|  |- price_history.csv  # Historical prices
```

## Requirements

- Python 3.10+
- SerpApi key

Install dependencies:

```bash
pip install streamlit pandas scikit-learn google-search-results
```

## Configuration

Set your SerpApi key in `config.py`:

```python
SERP_API_KEY = "your_key_here"
```

## Run the App

```bash
streamlit run app.py
```

Then open the local Streamlit URL shown in terminal (usually `http://localhost:8501`).

## How It Works

1. `app.py` takes a product name from the user.
2. `collect_prices.py` calls SerpApi (`google_shopping`) and saves top results to `data/price_history.csv`.
3. Prices are cleaned into numeric values in `price_utils.py`.
4. `prediction_model.py` trains a linear regression model on historical `date -> price`.
5. `analysis.py` finds the lowest current price and best website.
6. UI shows recommendation:
   - `BUY NOW` if predicted next price is higher than current
   - `WAIT` otherwise

## Data Format

`data/price_history.csv` uses:

- `product`
- `website`
- `url`
- `price`
- `date`

## Known Limitations

- Prediction is based on a very simple linear trend.
- Collected results are limited to a small top set from search results.
- Duplicate rows can be stored if the same search is repeated.
- Recommendation quality depends on data quality and volume.

## Troubleshooting

- `No products found`: try a different product query.
- `Prices could not be parsed`: source result prices were not in a parsable format.
- `No valid price history found yet`: run at least one successful search first.

## Next Improvements

- Move API key to environment variable (`.env`) instead of `config.py`
- De-duplicate history rows before saving
- Use time-series models for stronger forecasts
- Add product-level filtering/history views
