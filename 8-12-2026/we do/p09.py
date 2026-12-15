menu=int(input("Enter a menu choice(1-3):"))
match(menu):
    case 1:
        print("New ticket")
    case 2:
        print("Cancel ticket")
    case 3:
        print("View ticket")
    case _:
        print("Invalid choices")