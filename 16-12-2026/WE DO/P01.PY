n=int(input("Enter the value of n: "))
a = []
for i in range(n):
    a.append(int(input("Enter the elements: ")))
a.sort()
print(a[1])
