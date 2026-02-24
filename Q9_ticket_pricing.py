# Professional Movie Ticket Pricing System
# Calculates ticket cost based on age category and weekend discount

try:
    # Collecting user details
    viewer_age = int(input("Enter viewer age: "))
    booking_day = input("Enter day of the week: ").strip().capitalize()
    ticket_count = int(input("Enter number of tickets: "))

    # Validating inputs
    if viewer_age < 0 or ticket_count <= 0:
        print("Invalid input! Age cannot be negative and ticket count must be at least 1.")
    else:
        # Determining base ticket price
        if viewer_age < 3:
            base_price = 0
            category = "Infant"
        elif 3 <= viewer_age <= 12:
            base_price = 150
            category = "Child"
        elif 13 <= viewer_age <= 59:
            base_price = 300
            category = "Adult"
        else:
            base_price = 200
            category = "Senior Citizen"

        # Checking weekend discount
        weekend_days = ["Friday", "Saturday", "Sunday"]
        discount = 0

        if booking_day in weekend_days:
            discount = 0.20 * base_price

        final_price_per_ticket = base_price - discount
        total_amount = final_price_per_ticket * ticket_count

        # Displaying bill
        print("\n--- MOVIE TICKET BILL ---")
        print("Category            :", category)
        print("Base Ticket Price   : ₹", base_price)
        print("Discount Applied    : ₹", round(discount, 2))
        print("Final Ticket Price  : ₹", round(final_price_per_ticket, 2))
        print("Number of Tickets   :", ticket_count)
        print("--------------------------------")
        print("TOTAL AMOUNT        : ₹", round(total_amount, 2))

except ValueError:
    print("Invalid input! Please enter numeric values for age and ticket count.")