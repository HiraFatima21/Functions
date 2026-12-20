def average(*marks):
    total = 0

    for mark in marks:
        total += mark

    return total / len(marks)


print(average(80, 90, 70), average(55, 65))