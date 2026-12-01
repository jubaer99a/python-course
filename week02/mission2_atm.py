
# ATM Machine 💲

print("============= ATM Machine 💲 =============")
print()

total_balance = 25000
valid_pin = 1234

card_locked = False
chance = 1

while True:
    pin = int(input("Enter PIN: "))

    while pin != valid_pin:
        if (3 - chance) == 0:
            card_locked = True
            print("[ Warning: Card Locked ]")
            break

        print(f"You Have {3 - chance} More Chance")
        pin = int(input("Enter PIN: "))
        
        chance += 1

    if card_locked:
        break
    
    amount = 0
    
    while True:
        amount = int(input("Enter Amount: "))
        
        if amount > 20000:
            print("[ Warning: You Are Disable To Withdraw over 20k taka At A Time ]")
        elif amount > total_balance:
            print("[ Warning: You Don't Have That Much Amount In Your Acount ]")
        elif (amount % 500) != 0:
            print("[ Warning: Kindly Make Sure, The Amount Should Be Divisible By 500 ]")
        else:
            break
    
    if amount == 0:
        print("Unable To Withdraw")
    else:
        note_1000 = amount // 1000
        note_500 = amount % 1000 // 500
        total_balance -= amount
        print()
        print("----------------- Receipt -----------------")
        print(f"Total Withdrawal Amount: {amount} tk")
        print(f"1000 Notes -> {note_1000}")
        print(f"500 Notes -> {note_500}")
        print(f"Remaining Balance: {total_balance} tk")
        print("-------------------------------------------")

    stat = input("Want Another Transaction? (y/n): ")
    
    if stat == "n":
        print("Program Closed!")
        break

    