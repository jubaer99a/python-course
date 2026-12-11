
def add_meal(members: dict, data: list):
    for val in data:
        if members.get(val["name"]):
            members[val["name"]]["meals"] += val["meals"]
            print(f"-- {val["name"]}'s meals added successfully 🍝")
        else:
            print(f"// {val["name"]} not found 🐸")
    return members

def add_deposit(members: dict, data: list):
    for val in data:
        if members.get(val["name"]):
            members[val["name"]]["deposit"] += val["deposit"]
            print(f"-- {val["name"]} deposit {val["deposit"]} taka successfully 💵")
        else:
            print(f"// {val["name"]} not found 🐸")
    return members

def add_bazar(members: dict, bazar_list: list, bazar_data: list):
    for val in bazar_data:
        if members.get(val[1]):
            bazar_list.append(val)
            print(f"-- {val[1]} er {val[2]} takar bazar done ({val[0]}) ✅")
        else:
            print(f"// {val[1]} not found 🐸")
            
    return bazar_list

def total_meal_count(members: dict):
    total_meals = 0
    for val in members.values():
        total_meals += val["meals"]
    return total_meals

def total_bazar_amount(bazar_list: list):
    total_bazar_tk = 0
    for val in bazar_list:
        total_bazar_tk += val[2]
    return total_bazar_tk