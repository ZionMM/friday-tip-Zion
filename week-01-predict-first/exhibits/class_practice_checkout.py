def apply_discount(price, percent):
    if percent > 50:
        print("Too big")
    else:
        return price - price * percent / 100

def checkout(prices, percent):
    total = 0
    for p in prices:
        total = total + apply_discount(p, percent)
    return total

print(checkout([20, 40], 10))
print(checkout([20, 40], 60))

# Say your prediction out loud before you run this.
# Prediction:
# Actual:
# Explanation:
