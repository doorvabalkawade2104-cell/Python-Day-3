import re

text = "My age is 21 and my marks are 90"

result = re.finditer(r"\d+", text)

for i in result:
    print(i.group(), i.start(), i.end())