cart = ("Alex", ["apple", "milk"])

print("Owner:", cart[0])
print("Current cart:", cart[1])

add_item = input("\nWhat would you like to add to the cart? ")
cart[1].append(add_item)

remove_item = input("What would you like to remove from the cart? ")

if remove_item in cart[1]:
    cart[1].remove(remove_item)
    print(remove_item, "removed.")
else:
    print(remove_item, "is not in the cart.")

print("Updated cart:")
print("Owner:", cart[0])
print("Items:", cart[1])