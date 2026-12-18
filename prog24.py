import re

text = "Python,Java;C++ HTML"

result = re.split(r"[,; ]+", text)

print(result)