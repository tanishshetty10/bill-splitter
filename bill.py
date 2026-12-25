while True:
    try:
        n = int(input("Number of people: "))

        if n <= 0:
            print("Number of people must be greater than 0.")
            continue

        break

    except ValueError:
        print("Please enter a valid number.")
 
  
def get_exp(n):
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

            try:
                x = int(x)

                if x < 0:
                    print("Expense cannot be negative.")
                    continue

                total = total + int(x)

            except ValueError:
                print("Enter a valid whole number.")

        names.append(name)
        paid.append(total)

    return names, paid
  
 
def calc_exp(n, paid):
    

    grand_total = sum(paid)
    share = grand_total // n
    extra = grand_total % n

    balance = []
    shares = []

    for i in range(n):
        my_share = share + (1 if i < extra else 0)

        b = paid[i] - my_share

        balance.append(b)
        shares.append(my_share)

    return grand_total, balance, shares

def display_exp(names, paid, grand_total, balance, shares):

    print()
    print("Total spent: Rs", grand_total)
    print()

    for i in range(len(names)):
        print(names[i], "| paid: Rs", paid[i],
              "| share: Rs", shares[i],
              "| balance:", balance[i])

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



names, paid = get_exp(n)

grand_total, balance, shares = calc_exp(n, paid)

display_exp(names, paid, grand_total, balance, shares)