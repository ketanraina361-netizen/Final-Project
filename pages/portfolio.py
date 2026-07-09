import streamlit as st
import pandas as pd
import os

FILE = "data/portfolio.csv"

def show():

    st.title("💼 Portfolio Tracker")

    stock = st.text_input("Stock Symbol")

    qty = st.number_input(
        "Quantity",
        min_value=1,
        value=1
    )

    price = st.number_input(
        "Buy Price",
        min_value=0.0,
        value=0.0
    )

    if st.button("Save"):

        new_data = pd.DataFrame({
            "Stock":[stock],
            "Quantity":[qty],
            "Buy Price":[price]
        })

        if os.path.exists(FILE) and os.path.getsize(FILE) > 0:
            old = pd.read_csv(FILE)
            new_data = pd.concat([old,new_data],ignore_index=True)

        new_data.to_csv(FILE,index=False)

        st.success("Portfolio Saved")

    if os.path.exists(FILE) and os.path.getsize(FILE) > 0:

        df = pd.read_csv(FILE)

        st.subheader("My Portfolio")

        st.dataframe(df)
        df["Investment"] = df["Quantity"] * df["Buy Price"]
        st.write("### Total Investment")

        st.metric(
            "Amount",
            f"${df['Investment'].sum():,.2f}"
        )