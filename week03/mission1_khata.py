
# Bakir Khata 📄

print("=========== Bakir Khata 📄 ===========")


def add_due(khata, name, amount):
    if khata.get(name):
        khata[name] += amount
    else:
        khata[name] = amount

    return khata

def pay_amount(khata, name, amount=None):
    if khata.get(name):
        if amount:
            if amount >= khata[name]:
                print(f"-- {name} cleared all debt")
                print(f"-- Return {amount - khata[name]} taka to him/her")
                del khata[name]
            else:
                print(f"-- Due {khata[name] - amount} taka")
                khata[name] -= amount
        else:
            del khata[name]
            print(f"-- {name} cleared all debt")
    else:
        print("// Name not found")
        
    return khata

def total_due(khata: dict):
    due = 0
    
    for val in khata.values():
        due += val
    
    return due

def report(khata: dict):
    print()
    print("--------- Report 📃 ---------")
    for name, due in khata.items():
        print(f"{name} -> {due}")
        

def add_many(khata, entries):
    for (name, amount) in entries:
        if khata.get(name):
            khata[name] += amount
        else:
            khata[name] = amount
        
        
    return khata


def top_debtor_fn(khata: dict):
    top_debtor_name = ""
    top_debt_amount = 0
    
    for name, amount in khata.items():
        if khata[name] > top_debt_amount:
            top_debt_amount = amount
            top_debtor_name = name
    
    return (top_debtor_name, top_debt_amount)

khata = {}
due_tuple_list = []





while True:
    print()
    print("1. Add Due\n2. Add many\n3. Pay\n4. Total Due\n5. Top Debtor\n6. Report\n7. Exit")
    print()
    
    choice = int(input("Choose an option: "))
    
    if choice == 1:
        name = input("Name: ")
        amount = int(input("Amount: "))
        
        while True:
            if amount <= 0:
                print("// Enter a valid amount")
                amount = int(input("Amount: "))
            else:
                break
        
        khata = add_due(khata, name, amount)
        print("-- A new due added successfully")
    
    elif choice == 3:
        name = input("Name: ")
        amount = input("Amount: ") or None
        
        if amount == None:
            khata = pay_amount(khata, name, amount)
        else:
            amount = int(amount)
            while True:
                if amount <= 0:
                    print("// Enter a valid amount")
                    amount = int(input("Amount: "))
                else:
                    break
            khata = pay_amount(khata, name, amount)        
        
        
        
    
    elif choice == 4:
        print(f"-- Total due = {total_due(khata)}")           
    
    elif choice == 5:
        debtor = top_debtor_fn(khata)
        print(f"-- Top Debtor => {debtor}")   
        
    elif choice == 6:
        report(khata)
    
    elif choice == 2:
        count = int(input("Count: "))
        
        while True:
            if count <= 0:
                print("// Enter a valid number")
                count = int(input("Count: "))
            else:
                break
        
        for i in range(count):
            print(f"{i+1}nth ->")
            name = input("Name: ")
            amount = int(input("Amount: "))
            
            while True:
                if amount <= 0:
                    print("// Enter a valid amount")
                    amount = int(input("Amount: "))
                else:
                    break
            
            due_tuple_list.append((name, amount))
        
        khata = add_many(khata, due_tuple_list)
        print(f"-- {count} new dues added successfully")
    
    elif choice == 7:
        print("-- Khata closed")
        break
    
    else:
        print("// Invalid choice")