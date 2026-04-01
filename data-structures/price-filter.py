def price_filter(items, min_price):
    filtered=[]
    for item in items:
        if item["price"] >= min_price:
            filtered.append(item)
    return filtered
    
products = [
    {"item": "Bread", "price": 5},
    {"item": "Cheese", "price": 12},
    {"item": "Yogurt", "price": 8},
    {"item": "Chocolate", "price": 15}
]

result= price_filter(products , 10)
print(result)

 