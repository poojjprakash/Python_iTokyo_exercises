count=0
sum=0
while(count>=0):
    series=int(input("Enter a number: "))
    if(series<0):
        continue
    elif(series==0):
        break
    else:
        count+=1
        sum+=series
print(count)
print(sum)