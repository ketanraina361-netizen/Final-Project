import streamlit as st
from utils.crypto_api import get_crypto_price

def show():

    st.title("🪙 Cryptocurrency Dashboard")

    st.info("Live data powered by CoinGecko API")

    coins = {
        "₿ Bitcoin": "bitcoin",
        "⟠ Ethereum": "ethereum",
        "🟡 BNB": "binancecoin",
        "◎ Solana": "solana",
        "💧 XRP": "ripple",
        "🔵 Cardano": "cardano",
        "🐕 Dogecoin": "dogecoin",
        "⚫ TRON": "tron",
        "🥈 Litecoin": "litecoin",
        "🔗 Chainlink": "chainlink",
        "🏔 Avalanche": "avalanche-2",
        "🐶 Shiba Inu": "shiba-inu",
        "🟣 Polygon": "matic-network",
        "🌕 Polkadot": "polkadot",
        "⚙️ Uniswap": "uniswap",
        "💚 Stellar": "stellar",
        "🌀 Cosmos": "cosmos",
        "💎 Toncoin": "the-open-network",
        "🚀 Aptos": "aptos",
        "🔥 Sui": "sui",
        "⚡ Near Protocol": "near",
        "🏛 Maker": "maker",
        "🌊 Hedera": "hedera-hashgraph",
        "💠 Internet Computer": "internet-computer",
        "🟢 VeChain": "vechain",
        "🎯 Arbitrum": "arbitrum",
        "🧩 Optimism": "optimism",
        "🐸 Pepe": "pepe",
        "🐧 Pudgy Penguins": "pudgy-penguins",
        "🎮 Render": "render-token"
    }

    selected = st.selectbox(
        "Select Cryptocurrency",
        list(coins.keys())
    )
    custom = st.text_input(
        "Or Enter Coin ID (Optional)",
        ""
    ).lower()

    if custom:
        coin = custom
    else:
        coin = coins[selected]

    data = get_crypto_price(coin)

    if not data or coin not in data:
        st.error("❌ Cryptocurrency not found.")
        return

    usd = data[coin].get("usd", "N/A")
    inr = data[coin].get("inr", "N/A")

    coin_name = selected if not custom else custom.title()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("USD Price", f"${usd:,}")

    with col2:
        st.metric("INR Price", f"₹{inr:,}")

    with col3:
        st.metric("Selected Coin", coin_name)
    
    st.markdown("---")

    st.caption("MarketPulse AI © 2026")