import re
text ="$100 200 $300 400"

pattern =r"(?<!\$)\b\d+\b"

print(re.findall(pattern,text))