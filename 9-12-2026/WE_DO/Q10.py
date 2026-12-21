course_code = input("Enter the course code: ")

match course_code:
    case "PY":
        print("Python")
    case "JS":
        print("JavaScript")
    case "DB":
        print("Database")   
    case _:
        print("Invalid course code")