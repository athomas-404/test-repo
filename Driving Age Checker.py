import sys

print ("Hello! Welcome to the driving age checker.")

usrinput = input("Please enter your age: ")

if not usrinput.isdigit():
    print ("Please enter a valid number using only digits.")
    sys.exit()

usrinput = int(usrinput)

if usrinput >18:
    print ("Congrats you can drive!")

else:
    if usrinput >=16:
        print ("You can drive with a G1 license!")
    else:
        print ("Sorry you have to wait " + str(18-usrinput) + " years!")