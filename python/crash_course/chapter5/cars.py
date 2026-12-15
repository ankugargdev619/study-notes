cars = ["audi", "bmw", "subaru", "toyota"]

for car in cars:
    if car == "bmw":
        print(car.upper())
    else:
        print(car.title())


# Checking multiple conditions

age_0 = 22
age_1 = 18
if age_0 >= 21 and age_1 >= 21:
    print("Both are older")
age_1 = 22
if age_0 >= 21 and age_1 >= 21:
    print("Both are older")
