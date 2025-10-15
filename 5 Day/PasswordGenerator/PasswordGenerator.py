from caracteres import letters, numbers, symbols
import random 

print("Welcome to the Password Generator!") 

nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input("How many symbols would you like?\n"))
nr_numbers = int(input("How many numbers would you like?\n")) 

password = []

for letter in range(nr_letters):
   password.append(random.choice(letters()))

for symbol in range(nr_symbols):
    password.append(random.choice(symbols()))

for number in range(nr_numbers):
    password.append(random.choice(numbers()))

random.shuffle(password)
password = ''.join(password)
print(f"Your password is: {password}") 

