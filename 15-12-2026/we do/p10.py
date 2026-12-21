name = input("Enter attendee name: ")
quantity = int(input("Enter ticket quantity: "))
price = float(input("Enter price per ticket: "))

total = quantity * price

print("Using % formatting:")
print("Attendee: %s, Tickets: %d, Total: %.2f" % (name, quantity, total))

print("Using format():")
print("Attendee: {}, Tickets: {}, Total: {:.2f}".format(name, quantity, total))

print("Using f-string:")
print(f"Attendee: {name}, Tickets: {quantity}, Total: {total:.2f}")