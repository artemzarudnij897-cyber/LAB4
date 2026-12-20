text = input()
current = ""
shortest = ""
for ch in text:
    if ch.isalpha():
        current += ch
    elif current:
        if not shortest or len(current) < len(shortest):
            shortest = current
        current = ""
if current and (not shortest or len(current) < len(shortest)):
    shortest = current
print(shortest, len(shortest))