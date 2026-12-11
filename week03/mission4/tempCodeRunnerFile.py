
def add_deposit(members: dict, data: list):
    print(members)
    for val in data:
        if members.get(val["name"]):
            members[val["name"]]["deposit"] += val["deposit"]
            print(f"-- {val["name"]} deposit {val["deposit"]} taka successfully 💵")
        else:
            print(f"// {val["name"]} not found 🐸")
    return members