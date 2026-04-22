for i in range (5):
    for u in range (5):
        if u == 2:
            print("0", end=" ")
        else:
            print("X", end=" ")
    print()

print()

for i in range (4):
    for u in range (5):
        if u == 2:
            print("0", end=" ")
        elif (i == 1 or i == 2) and (u == 1 or u == 3):
            print ("0", end=" ")
        else:
            print ("X", end=" ")
    print()
