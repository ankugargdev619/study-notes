my_foods = ["pizza", "falafel", "carrot cake"]

# this copies the object completely
friend_foods = my_foods[:]
# this just points to the same object
# friend_foods = my_foods

my_foods.append("cannoli")
friend_foods.append("ice cream")

print(f"My foods are {my_foods}")
print(f"My friend foods are {friend_foods}")
