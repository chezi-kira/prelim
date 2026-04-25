def get_price_category(price):
    if price < 30:
        return "Budget"
    elif price < 100:
        return "Mid-range"
    else:
        return "Premium"
    
def check_stock_level(stock):
    if stock >= 30:
        return "OK"
    else:
        return "Oppss.. LOW STOCK - Reorder needed"

def save_product(name, price, stock, category, stock_status):
    with open('C:\\prelim\\inventory_record.txt', 'a') as file:
        file.write(f"Product: {name} | Price: {price:.2f} | Stock: {stock} | Price Category: {category} | Stock Status: {stock_status}\n")

while True:
    name = input("Enter product name: ")
    price = int(input("Enter product price (in pesos): "))
    stock = int (input("Enter quantity in stock: "))

    category = get_price_category (price)
    stock_status = check_stock_level (stock)

    print(f"Price Category: {category}")
    print(f"Stock Status: {stock_status}")

    save_product(name, price, stock, category, stock_status)     

    choice = input ("Do you want to add another product? (yes/no): ").lower()
    if choice != 'yes':
        print("Products saved.")
        break