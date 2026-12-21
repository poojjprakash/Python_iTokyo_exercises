c=[1,2,3,4]
try:
    a=int(input("Enter first number: "))
    b=int(input("Enter second number: "))
    result=a/b

    print(c[7])
except ZeroDivisionError:
    print("The divisor is zero")
except ValueError:
    print("Enter the correct value")



except IndexError:
    print("Index Error occurs")
finally:
    print("It is executed whether it has error or not")
    
