#print the pattern 
n=int(input("Enter a no:"))

for i in range(n):
    for j in range(i+1):
        if i%2==0:
            print("#", end =" ")
        else :
            print("*",end=" ")
    print()
