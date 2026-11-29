r = int(input("Enter rows: "))
c = int(input("Enter columns: "))

a = []
b = []

print("Enter matrix A:")
for i in range(r):
    row = list(map(int, input().split()))
    a.append(row)

print("Enter matrix B:")
for i in range(r):
    row = list(map(int, input().split()))
    b.append(row)
print("Addition:")
for i in range(r):
    for j in range(c):
        print(a[i][j] + b[i][j], end=" ")
    print()

print("Subtraction:")
for i in range(r):
    for j in range(c):
        print(a[i][j] - b[i][j], end=" ")
    print()

