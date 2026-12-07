a=int(input("Enter a number: "))
if(a<101):
 for i in range(0,101):
  if(i%5!=0):
   print(i)
   if(i==a):
     break
else:
 print("Invalid input")