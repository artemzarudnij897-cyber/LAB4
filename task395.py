text = input()
words = 0
in_word = False 
for ch in text:
    if ("a" <= ch <="z") or ("A" <= ch <= "Z"):
        if not in_word:
            words += 1
            in_word = True
    else:
        in_word = False
print(words)