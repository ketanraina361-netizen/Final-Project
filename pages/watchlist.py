import streamlit as st
import pandas as pd
import os

FILE = "data/watchlist.csv"

def show():

    st.title("⭐ Watchlist")

    stock = st.text_input("Enter Stock Symbol")

    if st.button("Add"):

        new = pd.DataFrame({
            "Stock":[stock.upper()]
        })

        if os.path.exists(FILE) and os.path.getsize(FILE) > 0:

            old = pd.read_csv(FILE)

            if stock.upper() not in old["Stock"].values:
                new = pd.concat([old,new],ignore_index=True)

            else:
                st.warning("Stock already added")

        new.to_csv(FILE,index=False)

        st.success("Added Successfully")

    if os.path.exists(FILE) and os.path.getsize(FILE) > 0:

        df = pd.read_csv(FILE)

        st.subheader("My Watchlist")

        st.dataframe(df)