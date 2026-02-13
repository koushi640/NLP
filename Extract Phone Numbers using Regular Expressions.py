import re

text = "Call me at 9876543210 or 9123456789."

numbers = re.findall(r'\b[6-9]\d{9}\b', text)

print("Phone numbers found:", numbers)
