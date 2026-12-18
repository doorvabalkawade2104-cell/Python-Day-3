import re

text = "12345"

result = re.fullmatch(r"\d+", text)

if result:
    print("Valid")
else:
    print("Invalid")