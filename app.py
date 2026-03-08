import streamlit as st
from collect_prices import get_prices
from prediction_model import predict_price
from analysis import find_cheapest
from price_utils import clean_price_series

st.title("Smart Buy - Product Price Prediction Agent")

product = st.text_input("Enter Product Name")

if st.button("Search Product"):

    df = get_prices(product)

    if df.empty:
        st.warning("No products found. Try a different search.")
        st.stop()

    st.subheader("Price Comparison")

    display_df = df.copy()
    if "url" in display_df.columns:
        display_df["buy_link"] = display_df["url"]
        st.dataframe(
            display_df[["product", "website", "price", "buy_link"]],
            column_config={
                "buy_link": st.column_config.LinkColumn(
                    "Buy Link",
                    display_text="Open",
                )
            },
        )
    else:
        st.dataframe(df)

    df["price"] = clean_price_series(df["price"])
    df = df.dropna(subset=["price"])

    if df.empty:
        st.warning("Prices could not be parsed for these results.")
        st.stop()

    st.subheader("Price Trend")

    st.line_chart(df["price"])

    predicted_price, current_price = predict_price()

    st.subheader("Price Prediction")

    st.write("Current Price:", current_price)
    st.write("Predicted Price:", predicted_price)

    if predicted_price > current_price:

        st.success("Recommendation: BUY NOW")

    else:

        st.warning("Recommendation: WAIT")

    cheapest = find_cheapest(df)

    st.subheader("Best Website To Buy")

    st.write("Website:", cheapest["website"])
    cheapest_url = str(cheapest.get("url", "")).strip()
    if cheapest_url and cheapest_url.lower() != "nan":
        st.link_button("Go to Best Deal", cheapest_url)
    else:
        st.write("Buy link not available for this record.")

    st.subheader("All Buy Links")
    for _, row in df.sort_values("price").iterrows():
        row_url = str(row.get("url", "")).strip()
        if row_url and row_url.lower() != "nan":
            st.markdown(f"- [{row['product']}]({row_url}) ({row['website']})")
