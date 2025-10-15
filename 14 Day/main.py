from game_data import data
import logo
import random 

score = 0
game_continue = True

print(logo.higher_lower()) 

random_info_a = random.choice(data) 
random_info_b = random.choice(data) 

while game_continue: 
    random_info_a = random_info_b
    random_info_b = random.choice(data)

    while random_info_b == random_info_a: 
        random_info_b = random.choice(data)

    print(f"Compare A: {random_info_a['name']}, {random_info_a['description']}") 
    print(logo.vs()) 
    print(f"Compare B: {random_info_b['name']}, {random_info_b['description']}") 

    choice = input("Who has more followers? Type 'A' or 'B': ").lower()

    if choice == 'a':
        if random_info_a['value'] > random_info_b['value']:
            score += 1
            print(f"\nYou're right! Current score: {score}")
        else:
            print(f"\nSorry, that's wrong. Final Score: {score}")
            play_again = input("Do you want to play again? (y/n): ").lower()
            if play_again == 'y':
                score = 0
                random_info_a = random.choice(data)
                random_info_b = random.choice(data)
                while random_info_b == random_info_a:
                    random_info_b = random.choice(data)
                print("\nRestarting the game!\n")
            else:
                print("Thanks for playing!")
                game_continue = False

    elif choice == 'b':
        if random_info_b['value'] > random_info_a['value']:
            score += 1
            print(f"\nYou're right! Current score: {score}")
        else:
            print(f"\nSorry, that's wrong. Final Score: {score}")
            play_again = input("Do you want to play again? (y/n): ").lower()
            if play_again == 'y':
                score = 0
                random_info_a = random.choice(data)
                random_info_b = random.choice(data)
                while random_info_b == random_info_a:
                    random_info_b = random.choice(data)
                print("\nRestarting the game!\n")
            else:
                print("Thanks for playing!")
                game_continue = False

    else:
        print(f"\nInvalid choice. Please type 'A' or 'B'.\n")