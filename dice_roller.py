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


from TkinterListGUI import TkinterListGUI


from tkinter import Toplevel, Entry, Text, Label, Button, N, E, NE, END 
from numpy.random import randint, choice
import json
import sys
import os


HOMEPATH = os.path.dirname(os.path.realpath(__file__))
DATAPATH = f"{HOMEPATH}\\data"
DICEPATH = f"{DATAPATH}\\dice_data.json"  
# sys.stderr  = open(f'{DATAPATH}\\errors.txt', "a")

if not os.path.exists(DICEPATH):
    with open(DICEPATH, 'w') as file:
        json.dump([], file, ensure_ascii=False, indent=4)

# overwriting dice data if it's corrupted
try: 
    json.load(open(DICEPATH, encoding="utf-8"))
except:
    with open(DICEPATH, 'w') as file:
        json.dump([], file, ensure_ascii=False, indent=4)

MAINFONT = ("Arial", 20)

# die types
TYPE = "type"
INTERVAL_TYPE = "interval"
LIST_TYPE     = "list"

# die attributes
NAME = "name"
MIN  = "min"
MAX  = "max"
STEP = "step"
LIST = "list"

# die attributes based on type
# (both types have name)
DIE_ATTR = {INTERVAL_TYPE: [MIN, MAX, STEP], LIST_TYPE: [LIST]}
LABELS = "labels"

# widgets for adding and editing widgets (name, min, max, step, list)
# in case of editing, it starts with the existing die attributes
def create_add_edit_widgets(top, die=None):
    # all labels for adding/editing dice that change based on die type are placed directly into the vector corresponding to the type
    # as opposed to the actual entries from where the values need to be extracted, the labels only need to be grid_remove'd and grid'ed
    add_edit_widgets = {INTERVAL_TYPE: {LABELS: []}, LIST_TYPE: {LABELS: []}}

    row = 0
    label = Label(top, text="Name", font=MAINFONT).grid(column=0, row=row, sticky=E)
    die_name = Entry(top, width=15, font=MAINFONT)
    die_name.grid(column=1, row=row)
    # editing, adding existing data
    if die: 
        die_name.insert(0, die[NAME])
    add_edit_widgets[NAME] = die_name

    row = 1
    label = Label(top, text="Min", font=MAINFONT)
    label.grid(column=0, row=row, sticky=E)
    add_edit_widgets[INTERVAL_TYPE][LABELS].append(label)
    die_min = Entry(top, width=15, font=MAINFONT)
    die_min.grid(column=1, row=row)
    # editing, adding existing data
    if die and MIN in die: 
        die_min.insert(0, die[MIN])
    add_edit_widgets[INTERVAL_TYPE][MIN] = die_min

    row = 2
    label = Label(top, text="Max", font=MAINFONT)
    label.grid(column=0, row=row, sticky=E)
    add_edit_widgets[INTERVAL_TYPE][LABELS].append(label)
    die_max = Entry(top, width=15, font=MAINFONT)
    die_max.grid(column=1, row=row)
    # editing, adding existing data
    if die and MAX in die: 
        die_max.insert(0, die[MAX])
    add_edit_widgets[INTERVAL_TYPE][MAX] = die_max

    row = 3
    label = Label(top, text="Step", font=MAINFONT)
    label.grid(column=0, row=row, sticky=E)
    add_edit_widgets[INTERVAL_TYPE][LABELS].append(label)
    die_step = Entry(top, width=15, font=MAINFONT)
    die_step.grid(column=1, row=row)
    # editing, adding existing data
    if die and STEP in die: 
        die_step.insert(0, die[STEP])
    add_edit_widgets[INTERVAL_TYPE][STEP] = die_step

    label = Label(top, text="List", font=MAINFONT)
    label.grid(column=0, row=1, sticky=NE)
    add_edit_widgets[LIST_TYPE][LABELS].append(label)
    die_list = Text(top, width=15, height=6, font=MAINFONT)
    die_list.grid(column=1, row=1, sticky=N)
    # editing, adding existing data
    if die and LIST in die: 
        die_name.insert(END, "\n".join(die[LIST]))
    add_edit_widgets[LIST_TYPE][LIST] = die_list

    return add_edit_widgets

def switch_die_type(widgets):
    # hiding widgets of current die type
    current_type = widgets[TYPE]

    # hiding the labels
    for label in widgets[current_type][LABELS]:
        label.grid_remove()

    # hiding the actual entries for type attributes
    for attr in DIE_ATTR[current_type]:
        widgets[current_type][attr].grid_remove()

    # switching die type
    current_type = LIST_TYPE if current_type == INTERVAL_TYPE else INTERVAL_TYPE
    widgets[TYPE] = current_type

    # showing labels of switched die type
    for label in widgets[current_type][LABELS]:
        label.grid()

    # showing the actual entries for type attributes
    for attr in DIE_ATTR[current_type]:
        widgets[current_type][attr].grid()

def add_edit_die(listGUI: TkinterListGUI, dice, die_pos=None, die_name_label=None):
    top = Toplevel()
    top.geometry("520x450")
    top.resizable(False, False)

    top.title("Add die")

    for column in range(3):
        top.columnconfigure(column, weight=1)

    for row in range(5):
        top.rowconfigure(row, weight=1)

    die = dice[die_pos] if die_pos else None
    add_edit_widgets = create_add_edit_widgets(top, die)
    # starting with interval if die has not been provided (when adding a new die) or die type is interval (and therefore MIN property is present)
    add_edit_widgets[TYPE] = LIST_TYPE if not die or MIN in die else INTERVAL_TYPE

    # running the swith once, so that only the current type property entries are displayed
    # since this function switches, we start with the opposite type
    switch_die_type(add_edit_widgets)

    # cancel, switch type, and edit buttons
    Button(top, command=lambda: top.destroy(), text="Cancel", font=MAINFONT).grid(column=0, row=4)
    Button(top, command=lambda: switch_die_type(add_edit_widgets), text="Switch type", width=10, font=MAINFONT).grid(column=1, row=4)
    Button(top, command=lambda: save_die(listGUI, top, dice, add_edit_widgets, die_pos, die_name_label), text="Save", font=MAINFONT).grid(column=2, row=4)

def save_die(listGUI: TkinterListGUI, top, dice, widgets, die_pos=None, die_name_label=None):
    die = {NAME: widgets[NAME].get()}

    if widgets[TYPE] == INTERVAL_TYPE:
        die[MIN]  = widgets[INTERVAL_TYPE][MIN].get()
        die[MAX]  = widgets[INTERVAL_TYPE][MAX].get()
        die[STEP] = widgets[INTERVAL_TYPE][STEP].get()

    else:
        die[LIST] = widgets[LIST_TYPE][LIST].get("1.0","end-1c").split("\n")

    # editing die at die_pos
    if die_pos is not None:
        dice[die_pos] = die
        die_name_label.configure(text=die[NAME])

    # adding new die
    else:
        dice.append(die)
        # adding die widgets to the list GUI
        die_pos = len(dice) - 1
        listGUI.changeItemsWidgets(create_die_widgets(listGUI, dice, die_pos))

    # saving changes
    with open(DICEPATH, 'w') as file:
        json.dump(dice, file, ensure_ascii=False, indent=4)

    # exit 'add die' window
    top.destroy()

# widgets for die in the list GUI
def create_die_widgets(listGUI: TkinterListGUI, dice, die_pos):
    # creating new list of die widgets
    die_widgets = []

    # die name label
    die_name_label = Label(listGUI.getRoot(), text=dice[die_pos][NAME], font=MAINFONT)
    die_widgets.append(die_name_label)

    # roll label
    die_roll_label = Label(listGUI.getRoot(), text="", font=MAINFONT)
    die_widgets.append(die_roll_label)

    # roll button
    die_widgets.append(Button(listGUI.getRoot(), command=lambda: roll_die(die_roll_label, dice[die_pos]), text="Roll", font=MAINFONT))

    # edit button
    die_widgets.append(Button(listGUI.getRoot(), command=lambda: add_edit_die(listGUI, dice, die_pos, die_name_label), text="Edit", font=MAINFONT))

    # delete button
    die_widgets.append(Button(listGUI.getRoot(), command=lambda: delete_die(listGUI, dice, die_pos), text='x', font=MAINFONT))

    return die_widgets

def roll_die(label, die):
    # interval type die
    if MIN in die:
        # for the sake of simplicity, we take the amount of steps from min value to max value, based on the value of step
        # and that way, we multiply a random number of steps (smaller or equal to the steps to max) with the value of step
        # and add it to the min value, to obtain a random value between min and max
        interval = (float(die[MAX]) - float(die[MIN])) // float(die[STEP])
        label.configure(text=str(float(die[MIN]) + float(die[STEP]) * randint(interval + 1)))
    # list type die
    else:
        # a simple choice from the list
        label.configure(text=choice(die[LIST]))

def delete_die(listGUI: TkinterListGUI, dice, die_pos):
    # unfortunately, all widgets have to be recreated when a die is deleted
    # since their position in both the dice vector and the widget lists have changed
    del dice[die_pos]
    listGUI.changeItemsWidgets(deleteItems=range(len(dice) + 1), addItems=[create_die_widgets(listGUI, dice, die_pos) for die_pos in range(len(dice))])

    # saving changes
    with open(DICEPATH, 'w') as file:
        json.dump(dice, file, ensure_ascii=False, indent=4)


def main():
    dice = json.load(open(DICEPATH, encoding="utf-8"))

    listGUI = TkinterListGUI(rootGeometry="750x600", rootTitle="Dice Roller", addFunction=lambda listGUI: add_edit_die(listGUI, dice), addText="Add new die", itemsShown=4, columnNo=5)

    listGUI.mainloop([create_die_widgets(listGUI, dice, die_pos) for die_pos in range(len(dice))])


if __name__=="__main__":
    main()