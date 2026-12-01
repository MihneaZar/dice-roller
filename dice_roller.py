# TODO1: git repo
# TODO2: more customizable rolls (Min, Max, Rolls)

import numpy as np
import subprocess
import cursor
import yaml
import sys
import os

HOMEPATH   = os.path.dirname(os.path.realpath(__file__))
DATAPATH   = f"{HOMEPATH}\\data"
DICEFILE   = f"{DATAPATH}\\dice_rolls.yaml"
sys.stderr = open(f'{DATAPATH}\\errors.txt', "a")

if not os.path.exists(DICEFILE):
    os.replace(f"{DATAPATH}\\dice_rolls_setup.yaml", DICEFILE)

DEFAULTMIN   = 1
DEFAULTMAX   = 20
DEFAULTROLLS = 1


def main():
    # edit the dice
    if "-e" in sys.argv or "--edit" in sys.argv:
        subprocess.run(f'explorer {DICEFILE}', capture_output=False, shell=True)
        return
    
    dice = yaml.safe_load(open(DICEFILE, encoding="utf-8"))
    # input(dice)

    for name in dice:
        # '_' at beginning of name to ignore die
        if name[0] == '_':
            continue

        die = dice[name]

        # non-case sensitive keys
        min_key   = next((key for key in die if key.lower() == "min"), None)
        max_key   = next((key for key in die if key.lower() == "max"), None)
        rolls_key = next((key for key in die if key.lower().startswith("roll")), None)

        # checking that the values exist in entry and that they are integers (otherwise default is used)
        min_val = die[min_key] if min_key and isinstance(die[min_key], int) else DEFAULTMIN
        max_val = die[max_key] if max_key and isinstance(die[max_key], int) else DEFAULTMAX
        roll_no = die[rolls_key] if rolls_key and isinstance(die[rolls_key], int) else DEFAULTROLLS

        # if the minimum value is bigger than the maximum value, the interval is empty and choice() poops out
        if max_val < min_val:
            print(f"{name}: None (Maximum value is bigger than minimum)\n")
            continue

        rolls = ", ".join([str(np.random.choice(np.arange(min_val, max_val + 1))) for _ in range(roll_no)])

        print(f"{name}: {rolls}\n")

    cursor.hide()
    input("Rolls finished, press enter to continue.\n")
    cursor.show()
    

if __name__=="__main__":
    main()