waitingvisitors=int(input("Read the number of waiting visitors: "))
opencounters=int(input("Read the number of open counters: "))
if(waitingvisitors>10):
    print("Another counter is opened.")
elif(opencounters==0):
         print("No counter is open")
else:
     print("No action is needed ")
