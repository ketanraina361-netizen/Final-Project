import streamlit as st
import yfinance as yf
import plotly.graph_objects as go


def show():

    st.title("📊 Live Stock Dashboard")

    stocks = {

        # 🇺🇸 USA
        "🍎 Apple": "AAPL",
        "🪟 Microsoft": "MSFT",
        "🔍 Alphabet (Google)": "GOOGL",
        "🛒 Amazon": "AMZN",
        "🚗 Tesla": "TSLA",
        "💻 NVIDIA": "NVDA",
        "📱 Meta": "META",
        "🎬 Netflix": "NFLX",
        "🖥 AMD": "AMD",
        "💾 Intel": "INTC",
        "🏢 IBM": "IBM",
        "☁ Oracle": "ORCL",
        "🎨 Adobe": "ADBE",
        "💳 Visa": "V",
        "💳 Mastercard": "MA",
        "🥤 Coca-Cola": "KO",
        "🍔 McDonald's": "MCD",
        "☕ Starbucks": "SBUX",
        "👟 Nike": "NKE",
        "🏰 Disney": "DIS",
        "📦 Walmart": "WMT",
        "📦 Costco": "COST",
        "💊 Pfizer": "PFE",
        "💉 Johnson & Johnson": "JNJ",
        "🏦 JPMorgan Chase": "JPM",

        # 🇮🇳 India
        "🇮🇳 Reliance": "RELIANCE.NS",
        "🏦 HDFC Bank": "HDFCBANK.NS",
        "💻 Infosys": "INFY.NS",
        "🧑‍💻 TCS": "TCS.NS",
        "🏭 Tata Motors": "TATAMOTORS.NS",
        "🚘 Maruti Suzuki": "MARUTI.NS",
        "⚡ Tata Power": "TATAPOWER.NS",
        "🏗 Larsen & Toubro": "LT.NS",
        "🛢 ONGC": "ONGC.NS",
        "🏦 ICICI Bank": "ICICIBANK.NS",
        "🏦 SBI": "SBIN.NS",
        "📡 Bharti Airtel": "BHARTIARTL.NS",
        "🛒 ITC": "ITC.NS",
        "💊 Sun Pharma": "SUNPHARMA.NS",
        "🥛 Nestlé India": "NESTLEIND.NS",
        "🧴 Hindustan Unilever": "HINDUNILVR.NS",
        "🧪 Asian Paints": "ASIANPAINT.NS",
        "🏍 Bajaj Auto": "BAJAJ-AUTO.NS",
        "🚲 Hero MotoCorp": "HEROMOTOCO.NS",
        "💰 Bajaj Finance": "BAJFINANCE.NS",

        # 🌍 Europe & Asia
        "🇩🇪 SAP": "SAP",
        "🇫🇷 LVMH": "MC.PA",
        "🇬🇧 HSBC": "HSBC",
        "🇯🇵 Sony": "SONY",
        "🇰🇷 Samsung": "005930.KS",
        "🇹🇼 TSMC": "TSM",
        "🇨🇳 Alibaba": "BABA",
        "🇨🇳 Tencent": "0700.HK"
    }

    selected = st.selectbox(
        "Select Company",
        list(stocks.keys())
    )

    custom = st.text_input(
        "Or Enter Stock Symbol (Optional)",
        ""
    ).upper()

    if custom:
        symbol = custom
        company_name = custom
    else:
        symbol = stocks[selected]
        company_name = selected

    ticker = yf.Ticker(symbol)

    # ---------------- Company Information ---------------- #

    try:
        info = ticker.get_info()
    except Exception:
        info = {}

    sector = info.get("sector") or "Not Available"
    industry = info.get("industry") or "Not Available"
    website = info.get("website") or "Not Available"
    employees = info.get("fullTimeEmployees") or "Not Available"

    c1, c2 = st.columns(2)

    with c1:
        st.info(f"**Sector:** {sector}")

    with c2:
        st.info(f"**Industry:** {industry}")

    c3, c4 = st.columns(2)

    with c3:
        st.info(f"**Employees:** {employees}")

    with c4:
        st.info(f"**Website:** {website}")

    # ---------------- Time Period ---------------- #

    period = st.selectbox(
        "Select Time Period",
        ["5d", "1mo", "3mo", "6mo", "1y", "5y"]
    )

    try:

        history = ticker.history(period=period)

        if history.empty:
            st.error("No market data available.")
            return

        history = history.dropna(subset=["Close"])

        if history.empty:
            st.error("No valid closing price data available.")
            return

        last = history.iloc[-1]

        current = float(last["Close"])
        high = float(last["High"])
        low = float(last["Low"])
        volume = int(last["Volume"])

        currency = "₹" if symbol.endswith(".NS") else "$"

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Current Price", f"{currency}{current:,.2f}")

        with col2:
            st.metric("Today's High", f"{currency}{high:,.2f}")

        with col3:
            st.metric("Today's Low", f"{currency}{low:,.2f}")

        with col4:
            st.metric("Volume", f"{volume:,}")

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=history.index,
                y=history["Close"],
                mode="lines",
                name="Closing Price",
                line=dict(width=3)
            )
        )

        fig.update_layout(
            title=f"{company_name} ({symbol})",
            template="plotly_dark",
            xaxis_title="Date",
            yaxis_title="Price",
            height=550,
            hovermode="x unified"
        )

        st.plotly_chart(fig, use_container_width=True)

    except Exception as e:
        st.error(f"Error: {e}")