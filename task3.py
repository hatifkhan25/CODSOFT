#password generator program

import random
import string

print(" --RANDOM PASSWORD GENERATOR-- ")

length = int(input("Enter the desired password length: "))

uppercase = string.ascii_uppercase
lowercase = string.ascii_lowercase
numbers = string.digits
symbols = string.punctuation

all_characters = uppercase + lowercase + numbers + symbols

if length <= 0:
    print("Password length should be greater than 0.")
else:
    password = ""

    for i in range(length):
        password += random.choice(all_characters)

    print("\nGenerated Password")
    print(password)

    upper = 0
    lower = 0
    digits = 0
    special = 0

    for ch in password:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
        elif ch.isdigit():
            digits += 1
        else:
            special += 1

    print("\nPassword Summary")
    print("Length              :", len(password))
    print("Uppercase Letters   :", upper)
    print("Lowercase Letters   :", lower)
    print("Digits              :", digits)
    print("Special Characters  :", special)

print("Password is generated!")
