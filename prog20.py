import re

text = "Python is easy to learn"

result = re.match("Python", text)

if result:
    print("Pattern matched")
else:
    print("Pattern not matched")