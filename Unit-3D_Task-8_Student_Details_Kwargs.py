def student(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

student(name="Arjun", maths=90, physics=85, chemistry=80)
