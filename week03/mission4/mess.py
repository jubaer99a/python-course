
# Mess er Meal Manager 🍝

from mess_utils import *
from datetime import datetime

print("================= Mess er Meal Manager 🍝 =================")

members = {
    "rafi": {"meals": 0, "deposit": 0},
    "niloy": {"meals": 0, "deposit": 0},
    "sakib": {"meals": 0, "deposit": 0},
}

bazar_list = []

while True:
    print()
    print("1. Add Meal\n2. Add Deposit\n3. Add Bazar\n4. Monthly Calculation\n5. Exit")
    print()
    
    choice = int(input("Choose an option: "))
    
    if choice == 1:
        count = int(input("Member count: "))
        member_list = []
        
        while True:
            if count <= 0:
                print("// Kindly enter a valid member count")
                count = int(input("Member Count: "))
            else:
                break
        
        for i in range(count):
            print(f"{i + 1}nth members ->")
            
            name = input("Name: ")
            meal_count = int(input("Meal Count: "))
            
            while True:
                if meal_count <= 0:
                    print("// Kindly enter a valid meal count")
                    meal_count = int(input("Meal Count: "))
                else:
                    break
            
            member_list.append({
                "name": name,
                "meals": meal_count
            })
        
        members = add_meal(members, member_list)
    
    elif choice == 2:
        count = int(input("Member count: "))
        member_list = []
        
        while True:
            if count <= 0:
                print("// Kindly enter a valid member count ⭕")
                count = int(input("Member Count: "))
            else:
                break
        
        for i in range(count):
            print(f"{i + 1}nth members ->")
                    
            name = input("Name: ")
            deposit_amount = int(input("Deposit Amount: "))
                    
            while True:
                if deposit_amount <= 0:
                    print("// Kindly enter a valid deposit amount ⭕")
                    deposit_amount = int(input("Deposit Amount: "))
                else:
                    break
                    
            member_list.append({
                "name": name,
                "deposit": deposit_amount
            })
        
        members = add_deposit(members, member_list)
    
    elif choice == 3:
        count = int(input("Bazar Count: "))
        member_bazar_list = []
        
        while True:
            if count <= 0:
                print("// Kindly enter a valid member count ⭕")
                count = int(input("Bazar Count: "))
            else:
                break
        
        for i in range(count):
            print(f"{i + 1}nth bazar details -> ")

            name = input("Name: ")
            bazar_date = input("Bazar Date: ")
            bazar_amount = int(input("Bazar Amount: "))
            
            while True:
                if bazar_amount <= 0:
                    print(f"// Kindly enter a valid bazar amount ⭕")
                    bazar_amount = int(input("Bazar Amount: "))
                else:
                    break
            
            member_bazar_list.append((bazar_date, name, bazar_amount))
        
        bazar_list = add_bazar(members, bazar_list, member_bazar_list)
        

    elif choice == 4:
        
        if len(bazar_list) == 0:
            print("// Ekhono kono bazar kora hoy ni")
            continue
        
        now = datetime.now()
        formatted = now.strftime("%Y-%m-%d %H:%M:%S")
        
        total_meals = total_meal_count(members)
        total_bazar = total_bazar_amount(bazar_list)
        meal_rate = total_bazar / total_meals
        total_deposit = 0
        
        # ke beshi bazar koreche?
        
        bazar_dict = {}
        
        beshi_bazar_name = "jubaer"
        beshi_bazar_amount = 0
        
        for val in bazar_list:
            if bazar_dict.get(val[1]):
                bazar_dict[val[1]] += val[2]
            else:
                bazar_dict[val[1]] = val[2]
        
        for key,amount in bazar_dict.items():
            if amount > beshi_bazar_amount:
                beshi_bazar_name = key
                beshi_bazar_amount = amount
        
        print("-------------- Monthly Expenses 💲 --------------")
        print(f"Date: {formatted}")
        print()
        print(f"Total Bazar -- {total_bazar}")
        print(f"Total Meal Count -- {total_meals}")
        print(f"Meal Rate -- {meal_rate}")
        
        for name,data in members.items():
            total_khoroch = data["meals"] * meal_rate
            total_deposit += data["deposit"]
            
            print("---------------------------------")
            print(f"{name} er jonno -> ")
            print(f"Khoroch -- {total_khoroch}")
            if total_khoroch > data["deposit"]:
                print(f"Dite hobe -- {total_khoroch - data["deposit"]} taka")
            else:
                print(f"Ferot pabe -- {data["deposit"] - total_khoroch} taka")
        
        print(f"-- Shobcheye beshi bazar koreche - {beshi_bazar_name} (৳{beshi_bazar_amount})")
        print(f"-- Remaining fund amount {total_deposit - (total_meals * meal_rate)} taka")
        
        print("------------------------------------------------")        
    
    elif choice == 5:
        print("-- Program closed successfully, thank you 💝")
        break
    
    else:
        print("// Invalid choice ❓")  
            
