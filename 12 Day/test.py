enemies = 1 

#ele entrou como 1 e saiu como 2
def increase_enemies(enemy):
    
    print(f"Enemies inside function: {enemies}")
    return enemy + 1



enemies = increase_enemies(enemies)
print(f"enemies outside function: {enemies}")

