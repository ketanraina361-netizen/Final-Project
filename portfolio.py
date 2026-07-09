portfolio = []

def add(stock, qty, price):

    portfolio.append(
        {
            "Stock": stock,
            "Quantity": qty,
            "Buy Price": price
        }
    )

def show():
    return portfolio
