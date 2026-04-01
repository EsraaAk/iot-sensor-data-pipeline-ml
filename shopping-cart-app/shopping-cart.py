def new_price(library,names, costs):
    for name in library:
        if  name["book"] == names:
            name["price"] = costs
            return library
    return library

def add_book(library, names, costs):
    for book in library:
         if book["book"] == names:
            book["qty"]+=1
            return library
         
    library.append({"book": names, "price": costs, "qty":1})
    return library
    
def subtotal(library):
    total=0
    for item in library:
        total += item["price"] * item["qty"]
    return total

def remove_book(library, names):
    for book in library:
        if book["book"] == names:
            library.remove(book)
            return True
    return False

def qty(library, names, new_qty):
    # invalid quantity
    if new_qty < 0:
        return False

    for book in library:
        if book["book"] == names:
            if new_qty == 0:
                library.remove(book)   
            else:
                book["qty"] = new_qty  
            return True
    return False

def update_price(library, names, costs): 
    for name in library: 
        if name["book"] == names and costs>0: 
            name["price"] = costs
            return True 
    return False


library = [
    {"book": "1984", "price": 20, "qty": 4},
    {"book": "dune", "price": 35, "qty": 2},
    {"book": "hamlet", "price": 15, "qty": 5}
]


new_item ="dune"
new_item_2="1984"
price_= 40
new_book="the alchemist"
cost_=25

removing_1="hamlet"
removing_2="animal farm"

print(new_price(library, new_item, price_))
print(add_book(library, new_book, cost_))  
print (add_book(library, new_item,cost_)) 
print(subtotal(library))


print(remove_book(library, removing_1))
print(remove_book(library, removing_2))
print(library)

print(qty(library, new_item_2, 3))
print(qty(library, new_item, 0))

print(update_price(library, "dune", 50))
print(update_price(library, "dune", -5))
print(update_price(library, "animal farm", 30))