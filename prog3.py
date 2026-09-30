#palindrome

Num=int(input("Enter a no:"))

sum=0
n=Num

while(n>0):
    sum=sum*10 +(n%10)
    n = n//10
if (Num==sum):
    print("palindrome")
