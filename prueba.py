import re

text = "The quick brown fox jumps over the lazy dog."
pattern = r"fox"

match = re.search(pattern, text)

if match:
    print(f"Pattern found: {match.group()}")
else:
    print("Pattern not found.")