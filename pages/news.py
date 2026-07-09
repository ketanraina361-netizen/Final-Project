import streamlit as st
from utils.news_api import get_news


def show():
    st.title("📰 Financial News")

    data = get_news()
    articles = data.get("articles", [])

    if not articles:
        st.info("News is temporarily unavailable. Please check your connection or try again later.")
        return

    for article in articles:
        title = article.get("title") or "Untitled"
        description = article.get("description") or "No description available."
        published_at = article.get("publishedAt") or "Unknown time"
        url = article.get("url")

        st.subheader(title)
        st.write(description)
        st.write(published_at)

        if url:
            st.markdown(f"[Read more]({url})")