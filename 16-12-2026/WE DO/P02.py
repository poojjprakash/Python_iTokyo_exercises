a = []
n = int(input("Enter the value of n: "))

for i in range(n):
    a.append(int(input("Enter the elements: ")))

print(a[2:7:])
print(a[0:6:])
print(a[3:6:])
print(a[::-1])
