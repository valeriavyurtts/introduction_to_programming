import random

superheroes = ["Batman", "Superman", "Harry Potter", "Xena", "Thor"]
villains = ["Joker", "Darth Vader", "Voldermort", "Dracula", "Thanos"]

def calculate_attack(character):
    return 10 + random.randint(0, len(character))



hero = random.choice(superheroes)
villian = random.choice(villains)



hero_attack = calculate_attack(hero)
villian_attack = calculate_attack(villian)




print(f"{hero} fights {villian}")
print(f"{hero} hits {hero_attack}.")
print(f"{villian} hits {villian_attack}.")



if (hero_attack > villian_attack):
    print(f"{hero} wins!")
elif (hero_attack < villian_attack):
    print(f"{villian} The Dark side wins!")
else:
    print("It's a draw!")