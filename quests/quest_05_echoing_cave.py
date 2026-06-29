# Quest 5: The Echoing Cave
# Goal: change the value stored in a variable over time

player_health = 100
print("Starting health:", player_health)

player_health = player_health - 25  # monster attacks
print("After monster attack:", player_health)

player_health = player_health + 10  # found a potion
print("After drinking potion:", player_health)

print("Final health:", player_health)
