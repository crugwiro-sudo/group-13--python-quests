# Quest 30: The Reflective Scribe
# Goal: go back over old code and explain it with comments
#
# Below is Quest 5 again, with extra comments explaining each part.

player_health = 100   # start the hero off at full health
print("Starting health:", player_health)

player_health = player_health - 25  # a monster attacks, so we lower health
print("After monster attack:", player_health)

player_health = player_health + 10  # a potion is found, so health goes back up a bit
print("After drinking potion:", player_health)

print("Final health:", player_health)  # show the health value after everything happened
