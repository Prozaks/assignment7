store = {
    "Laptop": {"price": 1200, "quantity": 5},
    "Headphone": {"price": 150, "quantity": 10},
    "Mouse": {"price": 40, "quantity": 20}
}

def add_product(store_dict, name, price, quantity):
    if name not in store_dict:
        store_dict[name] = {"price": price, "quantity": quantity}
        print(f"{name} added successfully")
    else:
        print(f"{name} already exists")
    return store_dict

def update_stock(store_dict, name, quantity):
    if name in store_dict:
        store_dict[name]["quantity"] += quantity
        print(f"Stock updated: {name} now has {store_dict[name]['quantity']} units")
    else:
        print(f"{name} does not exist in the store")

def sell_product(store_dict, name, quantity):
    if name in store_dict:
        if store_dict[name]["quantity"] >= quantity:
            store_dict[name]["quantity"] -= quantity
            print(f"Sold {quantity} {name}(s). Remaining: {store_dict[name]['quantity']}")
        else:
            print(f"Not enough {name} in stock. Only {store_dict[name]['quantity']} left")
    else:
        print(f"{name} does not exist in the store")

def display_inventory(store_dict):
    print("\n===== Store Inventory =====")
    for name, details in store_dict.items():
        print(f"{name}: Price = {details['price']}, Quantity = {details['quantity']}")
    print("============================\n")

def most_expensive_product(store_dict):
    if store_dict:
        product = max(store_dict.items(), key=lambda x: x[1]["price"])
        print(f"Most expensive product: {product[0]} ({product[1]['price']})")
        return product
    else:
        print("Store is empty")
        return None

def total_potential_sales(store_dict):
    total = sum(details["price"] * details["quantity"] for details in store_dict.values())
    print(f"Total potential sales = {total}")
    return total


# --------- Test Section ---------
add_product(store, "Keyboard", 100, 8)   # add new product
update_stock(store, "Laptop", 2)         # update stock
sell_product(store, "Mouse", 5)          # sell items
display_inventory(store)                 # show inventory
most_expensive_product(store)            # find most expensive
total_potential_sales(store)             # compute total sales



















































