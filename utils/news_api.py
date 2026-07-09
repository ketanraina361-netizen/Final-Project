import requests

API_KEY = "5f830913fd0d4a34b35ba30637b6e08a"

def get_news():

    url = f"https://newsapi.org/v2/top-headlines?category=business&language=en&apiKey={API_KEY}"

    response = requests.get(url)

    return response.json()