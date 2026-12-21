def calculate_bill(bill, discount):
    return bill - (bill * discount / 100)

def display_bill(bill, discount, prepaid):
    discounted_bill = calculate_bill(bill, discount)
    balance = discounted_bill - prepaid

    print("Original Bill:", bill)
    print("Discount:", discount, "%")
    print("Discounted Bill:", discounted_bill)
    print("Prepaid Amount:", prepaid)
    print("Balance Due:", balance)

display_bill(800, 10, 200)