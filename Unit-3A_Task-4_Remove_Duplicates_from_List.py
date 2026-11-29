lst = list(map(int, input("Enter elements: ").split()))
new_lst = []

for x in lst:
    if x not in new_lst:
        new_lst.append(x)

print("List without duplicates:", new_lst)
