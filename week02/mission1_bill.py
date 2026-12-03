
# Electricity Bill Machine ⚡

print("========== Electricity Bill Machine ⚡ ==========")
print()

name = input("Enter Name: ")
units = int(input("Enter Units: "))

amount_portions = []

isError = False
err_message = ""

bill = 0

if units < 0:
    isError = True
    err_message = "Unit can't be negative"
    
elif units == 0:
    amount_portions = []
        
elif units > 300:
    bill += 75 * 5
    bill += 125 * 7
    bill += 100 * 8
    bill += (units - 300) * 10
    
    amount_portions = [75 * 5, 125 * 7, 100 * 8, (units - 300) * 10]

elif units > 200:
    bill += 75 * 5
    bill += 125 * 7
    bill += (units - 200) * 8
    
    amount_portions = [75 * 5, 125 * 7, (units - 200) * 8]

elif units > 75:
    bill += 75 * 5
    bill += (units - 75) * 7
    
    amount_portions = [75 * 5, (units - 75) * 7]

else:
    bill += units * 5
    
    amount_portions = [units * 5]
    
vat = (bill + 50) * 0.05


# ekhane 50 holo demand charge ar 5% vat -> 0.05

if not isError:
    print()
    print("---------------- Receipt ----------------")
    print()
    print(f"Name: {name}")
    print(f"Total Unit: {units}")
    print()
    print("Unit Wise Amount: ")
    print("-----------------------------------------")
    
    count = 0
    
    for i in amount_portions:
        if count == 0:
            print(f"(1-75) units ⨉ 5 __________\t{i} taka")
        elif count == 1:
            print(f"(76-200) units ⨉ 7 _________\t{i} taka")
        elif count == 2:
            print(f"(201-300) units ⨉ 8 _________\t{i} taka")
        else:
            print(f"(301-{units}) units ⨉ 10 _________\t{i} taka")    

        count += 1
        
    print("-----------------------------------------")
    print(f"Sub Total _______________\t{bill} taka")
    print("Demand Charge _______________\t50 taka")
    print(f"Vat _______________\t\t{vat:.2f} taka")
    print("-----------------------------------------")
    print(f"Total Bill ___________\t\t{(bill + vat + 50):.2f} taka")
    print()
    
else:
    print(err_message)




