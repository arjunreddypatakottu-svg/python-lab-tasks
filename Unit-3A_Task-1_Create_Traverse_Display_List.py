n = int(input("Enter number of elements: "))
lst = []

for i in range(n):
    x = int(input("Enter element: "))
    lst.append(x)

print("List elements:")
for x in lst:
    print(x)
