lowerlimit=int(input())
upperlimit=int(input())
sum=0
print("-----------------Output-------------------")
for prime in range(lowerlimit,upperlimit+1):
    count=0
    for i in range(1,prime+1):
        if(prime%i==0):
            count+=1
    if(count==2):
        print(prime)
        sum+=prime
print(sum)