students = [("Ali", 72), ("Sara", 91), ("Hamza", 65)]

result = sorted(students, key=lambda x: x[1], reverse=True)

print(result)