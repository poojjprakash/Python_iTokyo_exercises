n=int(input("Enter a list of numbers: "))
a=[]
evenlist=[]
oddlist=[]
for i in range(n):
    a.append(int(input("Enter the elements:")))
for i in range(n):
    if(a[i]&1==1):
        oddlist.append(a[i])
    else:
        evenlist.append(a[i])

print("Even list is: ",evenlist)
print("Odd list is: ",oddlist)


