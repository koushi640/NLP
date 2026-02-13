import re

text = "The exam is on 12-03-2026 and the results will be on 25-04-2026."

dates = re.findall(r'\b\d{2}-\d{2}-\d{4}\b', text)

print("Dates found:", dates)
