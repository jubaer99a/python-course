
# Invitation List 📧 

print("=========== Invitation List Report 📧 ===========")
print()

def find_dupli(lst: list):
    dupli = set()
    unique = set()
    
    for val in lst:
        if val in unique:
            dupli.add(val)
        else:
            unique.add(val)
    
    return dupli


def clean(lst):
    unique = []
    
    for val in lst:
        if val not in unique:
            unique.append(val)
    
    return unique


def total_guests(cards, per_card=4):
    return cards * per_card

def all_guests(*lists):
    all_unique = set()
    
    for list in lists:
        all_unique = all_unique | set(list)
    
    return all_unique
    
groom_side = ["rahim chacha", "karim mama", "sumi khala", "jamal vai", "rahim chacha", "nasir sir"]
bride_side = ["sumi khala", "nasir sir", "rubi apa", "tanvir", "rubi apa"]

hall = ("Shapla Comunity Center", 25)
plate = 350

groom_side_dupli = find_dupli(groom_side)
bride_side_dupli = find_dupli(bride_side)

print(f"Groom side duplicate -> {groom_side_dupli}")
print(f"Bride side duplicate -> {bride_side_dupli}")

groom_side_unique = clean(groom_side)
bride_side_unique = clean(bride_side)

both_side_unique = set(groom_side_unique) | set(bride_side_unique)
total_card_count = len(both_side_unique)

print(f"Total card count -> {total_card_count}")

both_side_relatives = set(groom_side_unique) & set(bride_side_unique)

print(f"Both side realtives -> {both_side_relatives}")

only_groom_relatives = set(groom_side_unique) - set(bride_side_unique)
only_bride_relatives = set(bride_side_unique) - set(groom_side_unique)

print(f"Only groom side -> {only_groom_relatives}")
print(f"Only bride side -> {only_bride_relatives}")

total_gst = total_guests(total_card_count, 3)

if total_gst > hall[1]:
    print(f"{hall[0]} a {total_gst - hall[1]} jon beshi hoye jacche ⚠️")
else:
    print(f"Ekhono {hall[1] - total_gst} ta seat khali ache")

print(f"Total Costing = {total_gst * plate}")

# hall[1] = 30 -> tuple update kora jay na, eta fixed (immutable)

# Bonus feature


print("---------------------------------------------")

friend_lists = all_guests(["tanvir", "sakib"], ["jamal vai", "nirob"], ["alfi", "sabid"])
print(f"Friends Card Count = {len(friend_lists)}")
print()









