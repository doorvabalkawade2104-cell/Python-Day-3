import re

text = "Python is easy to learn"

result = re.search("easy", text)

if result:
    print("Found:", result.group())
    print("Position:", result.start())
else:
    print("Not found")