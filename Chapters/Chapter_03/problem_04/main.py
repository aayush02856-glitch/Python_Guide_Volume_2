# Import random with the alias rnd and simulate rolling two dice five times.

import random as rnd

def main():
    for roll in range(1,6):
        dice1 = rnd.randint(1,6)
        dice2 = rnd.randint(1,6)
        print(f"Roll {roll} : Dice 1 - {dice1}, Dice 2 - {dice2}")

main()