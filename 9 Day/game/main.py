import art
import os

art.logo()

name = input("What is your name? ")
price = input("What is your bid? $")
other_bids = input("Are there any other bidders? Type 'yes' or 'no': ")
os.system('cls' if os.name == 'nt' else 'clear') 

dictionary_name_price = {name: int(price)}

should_continue = True 

if other_bids.lower() == 'yes':
    while should_continue: 
        name = input("What is your name? ")
        price = input("What is your bid? $")
        other_bids = input("Are there any other bidders? Type 'yes' or 'no': ")   
        dictionary_name_price[name] = int(price)
        
        
        if other_bids.lower() == 'no':
            should_continue = False
        else: 
            os.system('cls' if os.name == 'nt' else 'clear') 
    


highest_bid = 0 
winner = ""

for name in dictionary_name_price: 
    big_amount = dictionary_name_price[name]
    if big_amount > highest_bid: 
        highest_bid = big_amount
        winner = name

os.system('cls' if os.name == 'nt' else 'clear')
print(f"The winner is {winner} with a bid of ${highest_bid}")

       




    
