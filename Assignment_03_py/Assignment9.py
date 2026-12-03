quantity = int(input("Enter quantity: "))

price = quantity * 5

if quantity > 50:
    discount = price * 15 / 100

elif quantity > 30:
    discount = price * 10 / 100

else:
    discount = 0

total = price - discount

print("Original Price:", price)
print("Discount:", discount)
print("Final Price:", total)