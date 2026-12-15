bicycles = ["trek", "cannodale", "redline", "specialized"]
print(bicycles)


# Accessing the items in the list
print(bicycles[0])

# Operations on top of the returned value
print(bicycles[0].title())

# Accessing last value
print(bicycles[-1])

# Replacing the values
motorcycles = ["honda", "yamaha", "suzuki"]
print(motorcycles)

motorcycles[0] = "ducati"
print(motorcycles)

# Adding a new value
motorcycles.append("honda")
print(motorcycles)

# Inserting a new value
motorcycles.insert(0, "benelli")
print(motorcycles)

# Removing element from a list
del motorcycles[0]
print(motorcycles)

# Removing using pop
print(motorcycles.pop())

# Popping from a certain position
print(motorcycles.pop(1))

# Removing by value
motorcycles.remove("suzuki")
print(motorcycles)
