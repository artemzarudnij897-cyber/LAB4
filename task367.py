text = input()
best_char = ""
best_count = 0
for ch in text:
    count = text.count(ch)
    if count > best_count:
        best_count = count
        best_char = ch
label = "пропуск" if best_char == " " else best_char
print(label, best_count)