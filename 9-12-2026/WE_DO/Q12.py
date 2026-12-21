meal_count = int(input("Enter the number of meals: "))
price = float(input("Enter the price of each meal: "))
total_cost = meal_count * price
print("Total cost of meals: $", f"{total_cost:.2f}")