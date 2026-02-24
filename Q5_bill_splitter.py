# Restaurant Bill Splitter
# Calculates tax, tip and per-person contribution

try:
    total_bill_amount = float(input("Enter total bill amount: "))
    number_of_people = int(input("Enter number of people: "))
    tax_percentage = float(input("Enter tax percentage: "))
    tip_percentage = float(input("Enter tip percentage: "))

    if number_of_people <= 0:
        print("Number of people must be at least 1.")
    else:
        tax_amount = total_bill_amount * tax_percentage / 100
        amount_after_tax = total_bill_amount + tax_amount
        tip_amount = amount_after_tax * tip_percentage / 100
        final_total_bill = amount_after_tax + tip_amount
        amount_per_person = final_total_bill / number_of_people

        print("\n--- BILL BREAKDOWN ---")
        print(f"Subtotal        : ₹{total_bill_amount:.2f}")
        print(f"Tax Amount      : ₹{tax_amount:.2f}")
        print(f"After Tax       : ₹{amount_after_tax:.2f}")
        print(f"Tip Amount      : ₹{tip_amount:.2f}")
        print(f"Total Bill      : ₹{final_total_bill:.2f}")
        print(f"Per Person Pays : ₹{amount_per_person:.2f}")

except ValueError:
    print("Invalid input! Please enter numeric values.")