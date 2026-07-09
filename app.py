import streamlit as st

from pages import home
from pages import stocks
from pages import crypto
from pages import portfolio
from pages import watchlist
from pages import news
from pages import login

st.set_page_config(
    page_title="MarketPulse AI",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

st.sidebar.title("📈 MarketPulse AI")

category = st.sidebar.radio(
    "Category",
    ["Dashboard", "Tools", "Account"]
)

if category == "Dashboard":
    page = st.sidebar.selectbox(
        "Choose Page",
        ["Home", "Stocks", "Crypto"]
    )

elif category == "Tools":
    page = st.sidebar.selectbox(
        "Choose Page",
        ["Portfolio", "Watchlist", "News"]
    )

else:
    page = "Login"

st.sidebar.title("📊 MarketPulse AI")
st.sidebar.caption("Real-Time Financial Dashboard")

st.sidebar.markdown("---")

st.sidebar.success("🟢 Dashboard Online")

st.sidebar.markdown("---")

if st.session_state.logged_in:
    st.sidebar.success("Logged In")

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()
else:
    st.sidebar.warning("Not Logged In")

if page == "Home":
    home.show()

elif page == "Stocks":
    stocks.show()

elif page == "Crypto":
    crypto.show()

elif page == "Portfolio":
    portfolio.show()

elif page == "Watchlist":
    watchlist.show()

elif page == "News":
    news.show()

elif page == "Login":
    login.show()
    
st.sidebar.markdown("---")
st.sidebar.caption("© 2027 Ketan Raina")