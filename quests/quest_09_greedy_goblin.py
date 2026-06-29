# Quest 9: The Greedy Goblin
# Goal: use modulo (%) to find the leftover amount after sharing

gold = 27
friends = 4

each_friend_gets = gold // friends   # whole number division
leftover = gold % friends            # what's left over

print("Each friend gets:", each_friend_gets)
print("Goblin keeps:", leftover)
