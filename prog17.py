#sum of digits

# n=int(input("Enter a no:"))
# sum=0
# for i in range (n):
#     sum+=i

# print("sum of digits :",sum)

n=int(input("Enter a no:"))

sum=0
while(n>0):
    sum=sum+(n%10)
    n = n//10
print(sum)
