salesData = [
    {"item": "Pen", "price": 20, "quantity": 3},
    {"item": "Book", "price": 200, "quantity": 2},
    {"item": "Bag", "price": 800, "quantity": 1}
]

def totalSales(sales):
    total = 0
    for item in sales:
        total += item["price"] * item["quantity"]
    print(total)
    return total

totalSales(salesData)