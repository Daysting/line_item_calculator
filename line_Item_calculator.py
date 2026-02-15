# Erick Hofer
# CIS261
# Line Item Calculator
def get_price():
    price = float(input("Enter the price of the item: "))
    if price < 0:
        print("Price cannot be negative. Please enter a valid price.")
        return get_price()
    elif price == 0:
        print("Price cannot be zero. Please enter a valid price.")
        return get_price()
    return price
def get_quantity():
    quantity = int(input("Enter the quantity of the item: "))
    if quantity < 0:
        print("Quantity cannot be negative. Please enter a valid quantity.")
        return get_quantity()
    elif quantity == 0:
        print("Quantity cannot be zero. Please enter a valid quantity.")
        return get_quantity()
    return quantity
def get_tax_rate():
    tax_rate = float(input("Enter the tax rate (as a percentage): "))
    if tax_rate < 0:
        print("Tax rate cannot be negative. Please enter a valid tax rate.")
        return get_tax_rate()
    return tax_rate / 100

def main():
    price = get_price()
    quantity = get_quantity()
    tax_rate = get_tax_rate()

    subtotal = price * quantity
    tax_amount = subtotal * tax_rate
    total = subtotal + tax_amount

    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Tax Amount: ${tax_amount:.2f}")
    print(f"Total: ${total:.2f}")
if __name__ == "__main__":
    main()
