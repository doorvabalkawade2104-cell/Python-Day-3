#find out if a number is power of two using binary operator


n = 16

if n > 0 and (n & (n - 1)) == 0:
    print("Power of Two")
else:
    print("Not a Power of Two")
