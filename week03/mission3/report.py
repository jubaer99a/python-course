from shop_utils import *

# Online Page Sells Report 📃

print("======================== Online Page Sales Report 📃 ========================")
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
product_sales = {}
district_wise_sales = {}

print("---------------------------------------------------------------------")
print(f"{'Order Id':<16}{'Product Price':<20}{'Delivery Charge':<22}{'Total':<16}")
for order in orders:
    product_amount = order_total(order)
    delivery_amount = 0
    if product_amount >= 1500:
        delivery_amount = 0
    else:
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

# product and district wise sales report ->

for order in orders:
    
    # district wise sales
    total_amount = order_total(order)
    if district_wise_sales.get(order["district"]):
        district_wise_sales[order["district"]] += total_amount
    else:
        district_wise_sales[order["district"]] = total_amount
    
    
    # product wise sales
    for item in order["items"]:
        if product_sales.get(item["name"]):
            
            product_sales[item["name"]]["qty"] += item["qty"]
            product_sales[item["name"]]["total"] += item["qty"] * item["price"]
            
        else:
            qty = item["qty"]
            total = item["qty"] * item["price"]
            
            product_sales[item["name"]] = {
                "qty": qty,
                "total": total
            }


sorted_product_sales = sorted(product_sales.items(), key=lambda item: item[1]["total"], reverse=True)

print("-- Product Wise Sales ->")
print(f"{'Product Name':<20}{'Quantity':<20}{'Total':<20}")

for key,val in sorted_product_sales:
    print(f"{key:<20}{val["qty"]:<20}{val["total"]:<20}")

print("---------------------------------------------------------------------")

sorted_district_wise_sales = sorted(district_wise_sales.items(), key=lambda item: item[1], reverse=True)

print("-- Dsitrict Wise Sales ->")
print(f"{'District':<20}{'Total':<20}")

for key,val in sorted_district_wise_sales:
    print(f"{key:<20}{val:<20}")

# finding the best district

best_district = "Dhaka"
best_district_total = 0
unique_district = 0

for district, total in district_wise_sales.items():
    unique_district += 1
    if total > best_district_total:
        best_district = district
        best_district_total = total

print(f"Best district -> {best_district} (৳{best_district_total})")
print(f"Unique District -> {unique_district}")
print("---------------------------------------------------------------------")

# customer wise sales

customer_wise_sales = {}

for order in orders:
    total = order_total(order)
    
    if customer_wise_sales.get(order["customer"]):
        customer_wise_sales[order["customer"]] += total
    else:
        customer_wise_sales[order["customer"]] = total

# finding best customer

best_customer = "Jubaer"
best_customer_total = 0

for name,amount in customer_wise_sales.items():
    if amount > best_customer_total:
        best_customer = name
        best_customer_total = amount

print(f"Best Customer -> {best_customer} (৳{best_customer_total})")

# finding the biggest order

biggest_order_id = 1
biggest_order_amount = 0

for order in orders:
    total = order_total(order)
    if total > biggest_order_amount:
        biggest_order_id = order["id"]
        biggest_order_amount = total

print(f"Biggest Order -> #{biggest_order_id} (৳{biggest_order_amount})")
