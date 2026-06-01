## Task 4 - Using map(): Apply GST to List of Prices


gst = lambda price: price + (0.18 * price)

prices = [100, 250, 400, 1200, 50]

prices_with_gst = list(map(gst, prices))

print("Original Prices:", prices)
print("Prices After GST:", prices_with_gst)