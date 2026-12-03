
# Bus Ticket Counter 🚌

print("============== Bus Ticket Counter 🚌 ==============")

print("Root: Dhaka -> Chattogram")
print("Total Seat: 40")
print("Fair Per Seat: 800৳")
print("For Student 20% Discount")
print("For Children 50% Discount")
print("100৳ Discount For Buying 5 or More Tickets")
print()
print("============= Main Menu 🎲 =============")

total_sales = 0
booked_seat = 0
ticket_price = 800

choice = 0

while True:
    print()
    print("1. Book Tikcet\n2. Check Bus Seat\n3. Today's Calculation\n4. Close The Counter")
    print()
    choice = int(input("Choose An Option: "))
    
    if choice == 1:
        total = 0
        tickets = input("Ticket Count: ")
        
        while tickets.isdigit() != True:
            print("Kindly Enter A Valid Number")
            tickets = input("Ticket Count: ")
        
        tickets = int(tickets)
        
        if tickets == 0:
            print("Nothing To Book")
            continue
        
        if (tickets + booked_seat) > 40:
            print(f"[ Warning: Only {40 - booked_seat} Seats Are Available ]")
            continue
        
        for i in range(tickets):
            type = input(f"Passanger {i + 1} Type: ")
            
            while type not in ["n", "s", "c", "N", "S", "C"]:
                print("Normal -> n, Student -> s, Children -> c")
                type = input(f"Passanger {i + 1} Type: ")
            
            if type == "c" or type == "C":
                total += ticket_price - (ticket_price * 0.5)
            elif type == "s" or type == "S":
                total += ticket_price - (ticket_price * 0.2)
            else:
                total += ticket_price
        
        if tickets >= 5:
            total -= 100
        
        total_sales += total
        booked_seat += tickets
        
        print("----------------- Receipt -----------------")
        print(f"Ticket Booked: {tickets}")
        print(f"Discount: {((ticket_price * tickets) - total):.2f}৳")
        print(f"Total Payable: {total:.2f}৳")    
    
    elif choice == 2:
        print("---------- Seat Details ----------")
        print("Total Seat: 40")
        print(f"Booked Seat: {booked_seat}")
        print(f"Available Seat: {40 - booked_seat}")
    
    elif choice == 3:
        print("---------- Today's Calculation ----------")
        print(f"Total Ticekt Sold: {booked_seat}")
        print(f"Total Sales: {total_sales:.2f}৳")
    
    elif choice == 4:
        print("Counter Closed!")
        break
    
    else:
        print("Kindly Choose A Valid Option")