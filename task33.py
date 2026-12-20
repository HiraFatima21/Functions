def add_all(*args):
    total = 0

    for number in args:
        total = total + number

    return total


print(add_all(10, 20, 30, 40))