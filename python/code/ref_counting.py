import sys

y = "hello"


def greet(message=y):
    print(message.capitalize() + " " + y)


messages = [y]

greet(*messages)

print(sys.getrefcount(y))
