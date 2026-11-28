# Collect trip details and budget inputs from the user
destination = input("Enter your destination: ").strip()
distance = float(input("Enter total distance in miles: "))
mpg = float(input("Enter your car's fuel efficiency (MPG): "))
gas_price = float(input("Enter current gas price per gallon ($): "))
nights = int(input("Enter number of nights: "))
hotel_cost = float(input("Enter average hotel cost per night ($): "))
food_budget = float(input("Enter daily food budget ($): "))

# Calculate fuel usage, category totals, and grand total
gallons = distance / mpg
gas_cost = gallons * gas_price
total_hotel = nights * hotel_cost
days = nights + 1
total_food = days * food_budget
grand_total = gas_cost + total_hotel + total_food

# Display the formatted road trip budget summary
print("\n=== Road Trip Budget Planner ===\n")
print(f"Destination: {destination}")
print(f"Distance: {distance:.2f} miles\n")
print("--- Cost Breakdown ---")
print(f"Gas ({gallons:.2f} gal @ ${gas_price:.2f}/gal):  ${gas_cost:.2f}")
print(f"Hotel ({nights} nights @ ${hotel_cost:.2f}):    ${total_hotel:.2f}")
print(f"Food ({days} days @ ${food_budget:.2f}):        ${total_food:.2f}")
print("-" * 29)
print(f"Estimated Total:               ${grand_total:.2f}")
                            
                       
