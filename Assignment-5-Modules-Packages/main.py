import shop_package.discount as disc

from shop_package.billing import calculate_total, apply_tax

print("Apply Discount:", disc.apply_discount(1000, 10))
print("Flat Discount:", disc.flat_discount(1000))

prices = [100, 200, 300]

total = calculate_total(prices)

print("Total Bill:", total)
print("Bill After 5% Tax:", apply_tax(total))