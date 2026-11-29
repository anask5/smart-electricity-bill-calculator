# function to calculate bill
def calculate_bill(units):
    if units <= 100:
        charge = units * 3.50
    elif units <= 200:
        charge = (100 * 3.50) + ((units - 100) * 5.00)
    elif units <= 400:
        charge = (100 * 3.50) + (100 * 5.00) + ((units - 200) * 6.50)
    else:
        charge = (100 * 3.50) + (100 * 5.00) + (200 * 6.50) + ((units - 400) * 8.00)

    if units > 300:
        duty = charge * 0.05
    else:
        duty = 0

    total = charge + duty + 50
    return total


readings = [
    ("H101", 1200, 1285),
    ("H102", 3400, 3590),
    ("H103", 560, 905),
    ("H104", 2210, 2466),
    ("H105", 980, 1420),
    ("H106", 1500, 1470)
]

valid_bills = {}
high_usage = set()

for house, prev, curr in readings:
    try:
        if curr < prev:
            raise ValueError("current reading is less than previous reading")
        
        units = curr - prev
        bill = calculate_bill(units)
        valid_bills[house] = (units, bill)

        if units > 200:
            high_usage.add(house)

    except ValueError as e:
        print("Invalid reading for", house, "-", e)

print()
print("House\tUnits\tBill")
for house in valid_bills:
    u = valid_bills[house][0]
    b = valid_bills[house][1]
    print(f"{house}\t{u}\t{b:.2f}")

print()
print("Houses with >200 units:", high_usage)

max_house = ""
max_bill = 0
total_bill = 0

for house in valid_bills:
    b = valid_bills[house][1]
    total_bill = total_bill + b
    if b > max_bill:
        max_bill = b
        max_house = house

avg_bill = total_bill / len(valid_bills)

print("Highest bill house:", max_house, f"({max_bill:.2f})")
print("Average bill:", f"{avg_bill:.2f}")

# checking for 300 units (for B1)
print("Bill for 300 units:", f"{calculate_bill(300):.2f}")