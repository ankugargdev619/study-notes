def letters():
    i = 0
    end = i + 10_00_00_000
    while i < end:
        yield i
        i += 1


for letter in letters():
    print(letter)
