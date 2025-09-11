text = input('enter text :')

corrected_text = ""

for word in text:
    if word == ' ':
        corrected_text += "..."
    else:
        corrected_text += word

print(corrected_text)
