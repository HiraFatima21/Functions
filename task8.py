
def student(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

student(name="Hira", age=21, city="Pakistan")
