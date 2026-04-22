text = input ("Enter your text : ")

words = 0
characters = 0
in_word = False

for word in text:
    if word !=" ":
        characters += 1

        if not in_word:
            words += 1
            in_word = True
    else:
        in_word = False

print ("Jumlah kata: ", words)
print("Jumlah caharcters: ", characters)