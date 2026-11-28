n = int(input("Enter number of vehicles: "))

lowest_cost = float("inf")
best_vehicle = ""

for i in range(n):
    name = input("Enter vehicle name: ")
    distance = float(input("Enter distance in km: "))
    mileage = float(input("Enter mileage (km/l): "))
    fuel_price = float(input("Enter fuel price per litre: "))

    fuel_needed = distance / mileage
    cost = fuel_needed * fuel_price

    print("Fuel Required =", fuel_needed, "litres")
    print("Travel Cost =", cost)

    if cost < lowest_cost:
        lowest_cost = cost
        best_vehicle = name

print("\nLowest Cost Vehicle =", best_vehicle)
print("Lowest Travel Cost =", lowest_cost)