## Task 5 - Using filter(): Filter Expensive Products

prices = [100, 250, 400, 1200, 50, 2000, 850]

greater_than_500 = list(filter(lambda price: price > 500, prices))

less_than_equal_500 = list(filter(lambda price: price <= 500, prices))

print("Prices Greater Than 500:", greater_than_500)
print("Prices Less Than or Equal to 500:", less_than_equal_500)