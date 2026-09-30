Num=int(input("Enter a no:"))

sum=0

while(Num>0):
    sum=sum+(Num%10)
    Num = Num//10

print(sum)
