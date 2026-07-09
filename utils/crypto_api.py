import requests

def get_crypto_price(coin):

    url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin}&vs_currencies=usd,inr"

    response = requests.get(url)

    return response.json()