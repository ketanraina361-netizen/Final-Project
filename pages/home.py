import streamlit as st
import yfinance as yf
import requests
from datetime import datetime


# ----------------------------
# Get Live Stock Price
# ----------------------------
def get_stock_price(symbol):
    try:
        ticker = yf.Ticker(symbol)
        history = ticker.history(period="2d")

        if history.empty:
            return None, None

        price = history["Close"].iloc[-1]

        if len(history) > 1:
            previous = history["Close"].iloc[-2]
        else:
            previous = price

        change = price - previous

        return round(float(price), 2), round(float(change), 2)

    except Exception:
        return None, None


# ----------------------------
# Get Crypto Prices
# ----------------------------
def get_crypto_prices():
    try:
        url = "https://api.coingecko.com/api/v3/simple/price"

        params = {
            "ids": "bitcoin,ethereum,solana,binancecoin,ripple",
            "vs_currencies": "usd",
            "include_24hr_change": "true"
        }

        response = requests.get(url, params=params, timeout=10)
        return response.json()

    except Exception:
        return {}


# ----------------------------
# Home Page
# ----------------------------
def show():

    st.title("📊 MarketPulse AI")
    st.subheader("Live Stock & Cryptocurrency Dashboard")

    st.markdown("---")

    # Dashboard Overview
    st.subheader("📊 Dashboard Overview")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("📈 Stocks", "50+")

    with c2:
        st.metric("🪙 Cryptos", "30+")

    with c3:
        st.metric("📰 News", "Live")

    with c4:
        st.metric("💼 Portfolio", "Active")

    st.markdown("---")

    # Market Status
    st.subheader("🌍 Market Status")

    now = datetime.now()

    st.success("🟢 Dashboard Running")

    st.write(
        f"**Last Updated:** {now.strftime('%d %b %Y | %I:%M:%S %p')}"
    )

    if st.button("🔄 Refresh Data"):
        st.rerun()

    st.markdown("---")

    # Live Stocks
    st.subheader("📈 Live Stock Prices")

    stocks = {
        "🍎 Apple": "AAPL",
        "🪟 Microsoft": "MSFT",
        "🔍 Google": "GOOGL",
        "🛒 Amazon": "AMZN",
        "🚗 Tesla": "TSLA",
        "💻 NVIDIA": "NVDA",
        "🇮🇳 Reliance": "RELIANCE.NS",
        "💻 Infosys": "INFY.NS"
    }

    cols = st.columns(4)

    for i, (company, symbol) in enumerate(stocks.items()):

        price, change = get_stock_price(symbol)

        if price is not None:
            cols[i % 4].metric(
                company,
                f"${price:,.2f}",
                f"{change:+.2f}"
            )

    st.markdown("---")

    # Crypto Prices
    st.subheader("🪙 Live Cryptocurrency Prices")

    crypto = get_crypto_prices()

    crypto_names = {
        "bitcoin": "₿ Bitcoin",
        "ethereum": "⟠ Ethereum",
        "solana": "◎ Solana",
        "binancecoin": "🟡 BNB",
        "ripple": "💧 XRP"
    }

    cols = st.columns(5)

    for i, (key, name) in enumerate(crypto_names.items()):

        if key in crypto:

            cols[i].metric(
                name,
                f"${crypto[key]['usd']:,.2f}",
                f"{crypto[key]['usd_24h_change']:.2f}%"
            )

    st.markdown("---")

    # About
    st.subheader("ℹ️ About MarketPulse AI")

    st.info(
        """
MarketPulse AI is a real-time financial dashboard built using **Python**, **Streamlit**, **Yahoo Finance**, **CoinGecko API**, **Plotly**, and **Pandas**.

### Features
- 📈 Live Stock Prices
- 🪙 Live Cryptocurrency Prices
- 📊 Interactive Charts
- 💼 Portfolio Tracker
- ⭐ Watchlist
- 📰 Financial News
- 🌍 Global & Indian Market Support
"""
    )

    st.markdown("---")

    st.caption("© 2027 MarketPulse AI | Developed by Ketan Raina")