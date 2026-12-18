import re

text = "My marks are 85, 90, 75 and 95"

result = re.findall(r"\d+", text)

print(result)