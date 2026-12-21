def check_prime(n):
    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True

def count_numbers(start, end):
    prime = 0
    composite = 0

    for i in range(start, end + 1):
        if i > 1:
            if check_prime(i):
                prime += 1
            else:
                composite += 1

    print("Prime Count:", prime)
    print("Composite Count:", composite)

count_numbers(1, 10)