#import random

#fileheroes = "heroes.txt"
#filevillains = "villains.txt"

#reuse
#def load_data(filename):
   # with open(filename, "r", encoding="utf-8") as file:
    #"r" - to read the data from file
        #data = file.readlines()
   # return random.choice(data).strip()





#list_of_character = load_data(filevillains)

#randomhero = load_data(fileheroes)
#randomvillain = load_data(filevillains)


#print(randomhero)
#print(randomvillain)

#hometask

import random

def load_data(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return file.read().splitlines()

# kahju on relva nime pikkuses
def attack(weapon):
    return random.randint(1, len(weapon))

hero = random.choice(load_data("heroes.txt"))
villain = random.choice(load_data("villains.txt"))
weapons = load_data("weapons.txt")

#hero ja villain saavad erinevad relvad
hero_weapon = random.choice(weapons)
villain_weapon = random.choice(weapons)
while villain_weapon == hero_weapon:
    villain_weapon = random.choice(weapons)


hero_health = 50
villain_health = 50
print(f"{hero} ({hero_weapon}) VS {villain} ({villain_weapon})")


# lahing kestab kuni keegi sureb
while hero_health > 0 and villain_health > 0:
    damage = attack(hero_weapon)
    villain_health = max(0, villain_health - damage)
    print(f"{hero} hits with {hero_weapon}: {damage} damage. {villain} health: {villain_health}")

    if villain_health > 0:
        damage = attack(villain_weapon)
        hero_health = max(0, hero_health - damage)
        print(f"{villain} hits with {villain_weapon}: {damage} damage. {hero} health: {hero_health}")
    print( )

# võitja nimetamine
if hero_health > 0:
    print(f"{hero} wins!")
else:
    print(f"{villain} wins!")
