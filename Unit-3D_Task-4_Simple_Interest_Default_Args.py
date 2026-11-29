def simple_interest(p, t, r=5):
    return (p * t * r) / 100

p = float(input("Enter principal: "))
t = float(input("Enter time: "))

print("Default rate interest:", simple_interest(p, t))
print("Explicit rate interest:", simple_interest(p, t, 8))
