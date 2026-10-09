#print the pattern 
n=int(input("Enter a no:"))

for i in range(n):
    for j in range(i+1):
        print("*",end=" ")
    print()
