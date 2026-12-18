import re

text = "caaat"

print(re.findall(r"a*", text))
print(re.findall(r"a+", text))
print(re.findall(r"a?", text))