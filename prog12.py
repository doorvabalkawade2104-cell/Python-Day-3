n=int(input("Enter no of rows :"))
for i  in range(n):
    print(' '*(n-i+1),end=" ")
    for j in range(2*i+1):
        if j==0 or j==2*i or i==(n-1):
            print(chr(65+j),end=" ")
        else:
            print(" ",end=" ")      
    print()


# i      sp           j   range             
# 0     5-0+1=6       1       0-0           ------A
# 1     5-1+1=5       3       0-2           -----A B C
# 2     5-2+1=4       5       0-4           ----A B C D
# 3     5-3+1=3       7       0-6           ---A B C D E F G
# 4     5-4+1=2       9       0-8           --A B C D E F G H I