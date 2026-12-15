coursecode=input("Enter an uppercase course code:")
match(coursecode):
    case "PY":
        print("Python")
    case "JV":
        print("Java")
    case "DB":
        print("Database")
    case _:
        print("Unknown courses")
