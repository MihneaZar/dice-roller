# TODO:
# - saving and reading dice (json file in data)
#
# - page for adding and editing dice: 
#   -> minimum, maximum, and step (the difference between two consecutive values in the interval, 1 if ints, 0.1 if at least one float)
#   -> list of possible options (ScrolledText)
#   -> button for switching between the two modes
#   -> cancel and save buttons
#
# - rolling die: 
#   -> maybe animation (change the label between random options from the interval/list)
#   -> (this one is probably too complicated for no reason) alternatively, instead of randomly selecting, run for a random amount of time and settle on an option
#   -> keep last roll (beyond current running of the program? eh probably no)
#   -> maybe history of rolls?
#
# - turn program into an exe maybe, since it's gui


from tkinter import Tk, Label, Button, LEFT, TOP
from tkinter.scrolledtext import ScrolledText


MAIN_FONT = ("Arial", 20)
DICE_PER_PAGE = 3
EXTRA_ROWS = 2 # one row for adding dice, one row for moving between dice pages
COLUMNS = 4


def main():
    root = Tk()
    root.geometry("1500x800")
    root.title("Dice Roller")

    # dices = []
    current_dices = ["test", "testing", "new test"]

    # configuring grid weights for (DICE_PER_PAGE+1)xCOLUMNS grid
    for i in range(DICE_PER_PAGE + EXTRA_ROWS):
        root.rowconfigure(i, weight=1)

    for i in range(COLUMNS):
        root.columnconfigure(i, weight=1)

    # rows with the dice (die name, last die roll, roll button, edit button)
    for pos in range(len(current_dices)):
        column = 0
        Label(root, text=current_dices[pos], font=MAIN_FONT).grid(column=column, row=pos)
        column += 1
        Label(root, text="", font=MAIN_FONT).grid(column=column, row=pos)
        column += 1
        Button(root, text="Roll die", font=MAIN_FONT).grid(column=column, row=pos)
        column += 1
        Button(root, text="Edit die", font=MAIN_FONT).grid(column=column, row=pos)

    # button for adding new die (regardless of whether this is the last page of dice or not)
    Button(root, text="+", font=MAIN_FONT).grid(column=0, row=len(current_dices))

    # buttons for moving between dice pages, TODO later
    Button(root, text="<", font=MAIN_FONT).grid(column=0, row=DICE_PER_PAGE + EXTRA_ROWS - 1)
    Button(root, text=">", font=MAIN_FONT).grid(column=COLUMNS - 1, row=DICE_PER_PAGE + EXTRA_ROWS - 1)

    root.mainloop()


if __name__=="__main__":
    main()