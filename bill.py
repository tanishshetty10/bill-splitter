n = int(input("Number of people: "))

names = []
paid = []

for i in range(n):
    name = input("Name of person " + str(i + 1) + ": ")
    total = 0
    print("Enter", name + "'s expenses (press Enter when done):")
    while True:
        x = input("  Rs ")
        if x == "":
            break
        total = total + int(x)
    names.append(name)
    paid.append(total)


grand_total = sum(paid)
share = grand_total // n
extra = grand_total % n

balance = []
print()
print("Total spent: Rs", grand_total)
print()
for i in range(n):
    my_share = share + (1 if i < extra else 0)
    b = paid[i] - my_share
    balance.append(b)
    print(names[i], "| paid: Rs", paid[i], "| share: Rs", my_share, "| balance:", b)

print()
print("(+ means gets money, - means has to pay)")
print()
print("Who pays whom:")

while True:
    giver = balance.index(min(balance))
    taker = balance.index(max(balance))
    amount = min(-balance[giver], balance[taker])
    if amount <= 0:
        break
    print(" ", names[giver], "pays", names[taker], "Rs", amount)
    balance[giver] += amount
    balance[taker] -= amount