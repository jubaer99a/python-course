
def order_total(order: dict):
    total = 0
    
    for item in order["items"]:
        total += item["price"] * item["qty"]
    
    return total


def delivery_charge(order: dict):
    if order["district"] == "Dhaka":
        return 60
    else:
        return 120