from shop_utils import *

# Online Page Sells Report 📃

print("======================== Online Page Sells Report 📃 ========================")
print()

orders = [
    {"id": 101, "customer": "Rafi", "district": "Dhaka",
     "items": [{"name": "T-shirt", "price": 350, "qty": 2},
               {"name": "Cap", "price": 200, "qty": 1}]},
    {"id": 102, "customer": "Nila", "district": "Chattogram",
     "items": [{"name": "Panjabi", "price": 1200, "qty": 1}]},
    {"id": 103, "customer": "Rafi", "district": "Dhaka",
     "items": [{"name": "T-shirt", "price": 350, "qty": 1},
               {"name": "Panjabi", "price": 1200, "qty": 1}]},
    {"id": 104, "customer": "Tania", "district": "Sylhet",
     "items": [{"name": "Cap", "price": 200, "qty": 3}]},
    {"id": 105, "customer": "Nila", "district": "Chattogram",
     "items": [{"name": "T-shirt", "price": 350, "qty": 4}]},
]

total_sales = 0
total_delivery_amount = 0

print("---------------------------------------------------------------------")
print(f"{'Order Id':<16}{'Product Price':<20}{'Delivery Charge':<22}{'Total':<16}")
for order in orders:
    product_amount = order_total(order)
    delivery_amount = delivery_charge(order)
    total = product_amount + delivery_amount
    
    total_sales += product_amount
    total_delivery_amount += delivery_amount
    
    print(f"#{order["id"]:<16}{product_amount:<20}{delivery_amount:<22}{total:<16}")
print("---------------------------------------------------------------------")

print(f"Sales: {total_sales}")
print(f"Delivery Amount: {total_delivery_amount}")
print(f"Total: {total_sales + total_delivery_amount}")
print("---------------------------------------------------------------------")

