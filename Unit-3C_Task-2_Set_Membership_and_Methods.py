s = {10, 20, 30, 40}

print("Set:", s)
print("Membership:", 20 in s)

s.add(50)
print("After add:", s)

s.remove(10)
print("After remove:", s)

s.discard(100)
print("After discard:", s)
