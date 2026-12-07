a = set()
n1 = int(input("How many items in Set A? "))
for i in range(n1):
    val = input(f"Enter Set A item {i + 1}: ").lower()
    a.add(val)

b = set()
n2 = int(input("How many items in Set B? "))
for i in range(n2):
    val = input(f"Enter Set B item {i + 1}: ").lower()
    b.add(val)

if input("Do union? (y/n): ").lower() == "y":
    print("Union:", a | b)