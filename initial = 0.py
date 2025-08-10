initial = 0

def choices():
    print("Press 1 for deposit")
    print("Press 2 for withdraw")
    print("Print 3 for balance check")
    print("Press 4 for cancel")
    choice = int(input("Enter your choice: "))
    return choice

def deposit():
    global initial
    add = int(input("enter the deposit amount: "))
    initial = initial + add
    print(f"you deposited {add}")
    return initial

def withdraw():
    global initial
    subt = int(input("Enter the withdraw amount: "))
    if subt > initial:
        print("Insufficient balance")
    else:
        initial = initial - subt
    return initial

def checkbalance():
    print(f"you have total {initial} amount ")
    return

def close():
    print("Good Bye")
    return

while True:
    choice = choices()
    match choice:
        case 1:
            deposit()
        case 2:
            withdraw()
        case 3:
            checkbalance()
        case 4:
            close()
            break
        case _:
            print("Invalid number")