#accept the name and chrck if its palindrome

s=input("Enter a name")

if s == s[::-1] :
    print("palindrome string")
else:
    print("not a palindrome")