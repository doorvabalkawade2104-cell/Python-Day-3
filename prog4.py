
arr = [10, 3, 45, 6, 8, 23, 42, 56, 30]

max1 = max2 = float('-inf')
min1 = min2 = float('inf')

for num in arr:

    # Maximum
    if num > max1:
        max2 = max1
        max1 = num
    elif num > max2 and num != max1:
        max2 = num

    # Minimum
    if num < min1:
        min2 = min1
        min1 = num
    elif num < min2 and num != min1:
        min2 = num

print("1st Max:", max1)
print("2nd Max:", max2)
print("2nd Min:", min2)
print("1st Min:", min1)