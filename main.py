import random

import string

length =int(input("Choose a length for the password: "))

use_letters = input("Include Letters? y/n: ")

use_numbers = input("Include Numbers? y/n: ")

use_symbols = input("Include Special Characters? y/n: ")

characters = ""

if use_letters == "y":
    characters += string.ascii_letters

if use_numbers == "y":
    characters += string.digits

if use_symbols == "y":
    characters += string.punctuation

if characters == "":
    print("You need to Choose atleast one option.")
else:
    password = "".join(random.choice(characters) for _ in range(length))
    print("Your password:" , password)
    
