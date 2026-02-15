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
    try:
        user_input = input("Enter the quantity of the item: ")
        if '.' in user_input:
            print("Quantity must be a whole number. Please enter a valid quantity.")
            return get_quantity()
        quantity = int(user_input)
    except ValueError:
        print("Quantity must be a whole number. Please enter a valid quantity.")
        return get_quantity()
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
    print("=" * 40)
    print("      LINE ITEM CALCULATOR")
    print("=" * 40)
    
    grand_subtotal = 0
    grand_tax = 0
    item_count = 0

    while True:
        item_count += 1
        print(f"\n--- Item {item_count} ---")
        price = get_price()
        quantity = get_quantity()
        tax_rate = get_tax_rate()

        subtotal = price * quantity
        tax_amount = subtotal * tax_rate

        grand_subtotal += subtotal
        grand_tax += tax_amount

        print(f"Item Subtotal: ${subtotal:.2f}")
        print(f"Item Tax: ${tax_amount:.2f}")

        running_total = grand_subtotal + grand_tax
        print(f"\nRunning Totals:")
        print(f"  Subtotal: ${grand_subtotal:.2f}")
        print(f"  Tax: ${grand_tax:.2f}")
        print(f"  Total: ${running_total:.2f}")

        add_another = input("\nAdd another item? (yes/no): ").strip().lower()
        if add_another not in ["yes", "y"]:
            break

    total = grand_subtotal + grand_tax
    print(f"\n--- Final Totals ---")
    print(f"Total Line Items: {item_count}")
    print(f"Subtotal: ${grand_subtotal:.2f}")
    print(f"Tax Amount: ${grand_tax:.2f}")
    print(f"Total: ${total:.2f}")
if __name__ == "__main__":
    main()
