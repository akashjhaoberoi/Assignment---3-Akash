## Task 6 - Combined Utility Function

def process_prices(prices):
    discounted_prices = list(
        map(lambda price: price - (price * 10 / 100), prices)
    )

    filtered_prices = list(
        filter(lambda price: price > 300, discounted_prices)
    )

    return discounted_prices, filtered_prices


discounted_prices, filtered_prices = process_prices(
    [100, 500, 900, 50, 750]
)

print("Discounted Prices:", discounted_prices)
print("Filtered Prices:", filtered_prices)