from art_for_hands import rock 
from art_for_hands import paper
from art_for_hands import scissors 
import random 


print("Welcome to Rock, Paper, Scissors!\n") 

user_choice = input("Type 0 for Rock, 1 for Paper, 2 for Scissors: ") 

if user_choice not in ["0", "1", "2"]:
    print("Invalid choice. Please try again.") 
    exit() 

user_choice = int(user_choice)
random_choice_computer = random.randint(0, 2) 


if user_choice == 0: 
    print("You chose Rock\n")
    rock()
elif user_choice == 1:
    print("You chose Paper")
    paper()
elif user_choice == 2:
    print("You chose Scissors")
    scissors()

    
if random_choice_computer == 0: 
    print("Computer chose Rock")
    rock()
elif random_choice_computer == 1:
    print("Computer chose Paper")
    paper()
elif random_choice_computer == 2:
    print("Computer chose Scissors")
    scissors()

#Resultado do Jogo 

print("\nResult of the Game:")

if user_choice == random_choice_computer: 
    print("It's a draw!")
elif (user_choice == 0 and random_choice_computer == 2) or \
     (user_choice == 1 and random_choice_computer == 0) or \
     (user_choice == 2 and random_choice_computer == 1):
    print("You win!")
else:
    print("You lose!")




