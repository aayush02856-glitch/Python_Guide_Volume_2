# Given a dictionary of prices, build a new dictionary in which 
# every price above 100 is reduced by 10% and the others are unchanged.

# Suppose the data is :
prices = {
    "apple" : 120.00,
    "banana": 50.00,
    "milk"  : 65.00,
    "bread" : 45.00,
    "eggs"  : 90.00,
    "rice"  : 80.00
}

new_prices = { item : price - price * 0.1 for item , price in prices.items() }

print("Original Prices : ",prices)
print("New Prices      : ",new_prices)