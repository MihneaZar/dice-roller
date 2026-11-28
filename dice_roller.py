# TODO1: git repo
# TODO2: more customizable rolls (Min, Max, Rolls)

from random import choice
import sys
import os

HOMEPATH = os.path.dirname(os.path.realpath(__file__))
DATAPATH = f"{HOMEPATH}/data"
DATAFILE = f"{DATAPATH}/data.json"

class CustomError(Exception):
    """Exception raised for custom error scenarios."""

    def __init__(self, message):
        self.message = message
        super().__init__(self.message)


def main():
    if "-s" in sys.argv or "--set" in sys.argv:
        try:
            min_val = int(input("Minimum value (integer): "))
            max_val = int(input("Maximum value (integer): "))
            
            if max_val < min_val:
                raise CustomError("Minimum value is higher than maximum value")
            
            with open(DATAFILE, 'w') as file:
                file.write(f"{min_val}\n{max_val}")
        except Exception as e:
            print("\n{e} Try setting the interval again.")
        finally:
            return
        
    with open(DATAFILE) as file:
        min_value = int(file.readline())
        max_value = int(file.readline())
            
    print(f"\n\nRolled {min_value} to {max_value}: {choice([i for i in range(min_value, max_value + 1)])}")

if __name__=="__main__":
    main()