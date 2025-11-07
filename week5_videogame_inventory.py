def find_item_index(item_names, item_name):
    for i in range(len(item_names)):
        if item_names[i] == item_name:
            return i
    return -1

def process_inventory_events(initial_items, initial_quantities, events):
    items = initial_items[:]
    quantities = initial_quantities[:]

    for event in events:
        command = event[0]
        item_name = event[1]

        if len(event)>2:
            quantity = event[2]
        else:
            quantity = None
        index = find_item_index(items, item_name)

        if command == 'PICKUP':
            index = find_item_index(items, item_name)
            if index != -1:
                quantities[index] = quantities[index] + quantity
            else:
                items.append(item_name)
                quantities.append(quantity)

        elif command == "USE":
            if index != -1 and quantities[index] >= quantity:
                quantities[index] = quantities[index] - quantity
                if quantities[index] <= 0:
                    items.remove(item_name)
                    quantities.pop(index)

        
        elif command == "DROP":
            if index != -1:
                items.remove(item_name)
                quantities.pop(index)

    return items, quantities


items = ["Sword", "Health Potion", "Gold Coin"]
quantities = [1, 5, 100]
game_events = [
    ["PICKUP", "Gold Coin", 50],
    ["USE", "Health Potion", 2],
    ["DROP", "Sword"],
    ["PICKUP", "Magic Scroll", 1],
    ["USE", "Health Potion", 3]
]

final_items, final_quantities = process_inventory_events(items, quantities, game_events)
print("Final Inventory:")
print("final_items:", final_items)
print("final_quantities:", final_quantities)