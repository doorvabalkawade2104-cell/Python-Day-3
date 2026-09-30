num = int(input("Enter a no:"))

flag = 0

for i in range(2,(num//2)+1):         #n-1
    if (num % i == 0 ):
        flag=1
    break

if (flag==0):
    print("No is prime")
else:
    print("No is not prime")

