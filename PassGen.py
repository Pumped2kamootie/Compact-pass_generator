import random 

length = int(input("Enter the length of the password:"))
letters = input("include letters? (y/n): ")
numbers = input("include numbers? (y/n): ")
symbols = input("include symbols? (y/n): ")
characters = ""

print("Generating password...")
if letters == "y":
    characters += "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
if numbers == "y":
    characters += "0123456789"
if symbols == "y":
    characters += "!@#$%^&*()_+-=[]{}|;:,.<>?/~`"
password = "".join(random.choice(characters) for i in range(length))
print("Your password is:", password)