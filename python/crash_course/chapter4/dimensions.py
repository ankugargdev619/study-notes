dimensions = (200, 50)
print(dimensions[0], dimensions[1])

# Assignment is not supported by tuples, they are immmutable
# This will throw an error
# dimensions[0] = 250

# Iterating through the tuples
for dimenstion in dimensions:
    print(dimenstion)

# Existing tuple object cannot be modified but it can overwritten by a new object
dimensions = (400, 100)
print(dimensions)
