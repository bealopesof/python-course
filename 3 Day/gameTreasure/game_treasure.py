from art_treasure import treasure_art

# Display the art 
treasure_art()

print("Welcome to Treasure Island a Bea.")
print("Your mission is to find the treasure.\n") 

print("You are on the island and you see two trails.\n")
decision_left_or_right = input("Are you going to take the left or right trail?")

if decision_left_or_right.lower() == "left": 
    print("You find a river blocking the path.")

    decision_swin_or_build = input("Do you try to swin or build a raft? (Swin/Build)")

    if decision_swin_or_build.lower() == "swin":
        print("Current takes you away. GAME OVER")

    elif decision_swin_or_build.lower() == "build":
        print("You go through and find the treasure! YOU WIN!!!!!!")

    else:
        print("You didn't decide anything, so you die burned by the flames that come out of Bea's hands MUAHAHAH")

elif decision_left_or_right.lower() == "right":
    print("You find an abandoned cabin.") 

    decision_investigate_or_follow = input("Do you go in to investigate or follow the trail around? (Investigate/Follow) ") 

    if decision_investigate_or_follow.lower() == "investigate":
        print("The bear appears and eats you. GAME OVER")

    elif decision_investigate_or_follow.lower() == "follow":
        print("You find a bridge to cross the river. (VOLTE PARA O RIO)")

    else:
        print("You get lost in the forest and never return. GAME OVER.")

else:
    print("You didn't decide on any side and you die in agony, because it's BEA's world MUAHAHA")
    
