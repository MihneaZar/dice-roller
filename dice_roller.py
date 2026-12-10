# TODO:
# -> README documentation

from tkinter import Toplevel, Entry, Text, Label, Button, N, E, NE, END 
from tkinter.messagebox import showerror, askyesno, WARNING
from TkinterListGUI import TkinterListGUI
from numpy.random import randint, choice
from pathlib import Path
import shutil
import json
import os


# this path is simply for moving the initial 'dice_roller_data.json' (with the default dice)
# from the project's 'data' folder into the current user's home directory
HOMEPATH = os.path.dirname(os.path.realpath(__file__))
# for whatever reason, when using the pyinstaller --onedir version of the exe, HOMEPATH is in '_internal'
if HOMEPATH[-1] in ['/', '\\']: # just to be absolutely sure there's no problem
    HOMEPATH = HOMEPATH[:-1]
# calculating position of the last directory
last_dir = max(HOMEPATH.rfind('/'), HOMEPATH.rfind('\\'))
# this is for running the .exe instead of .py
# if last directory is '_internal', move up one directory
if HOMEPATH[last_dir + 1:] == "_internal":
    HOMEPATH = HOMEPATH[:last_dir]
# project's 'data' folder
DATAPATH = f"{HOMEPATH}\\data"

# this is the actual file used for saving dice data, once it's been moved from the 'data' folder
DICEPATH = f"{Path.home()}\\dice_roller_data.json"

# moving 'dice_roller_data.json' from 'data' to user homedir 
if not os.path.exists(DICEPATH) and os.path.exists(f"{DATAPATH}\\dice_roller_data.json"):
    shutil.move(f"{DATAPATH}\\dice_roller_data.json", DICEPATH)

# overwriting dice data if it's corrupted
try: 
    json.load(open(DICEPATH, encoding="utf-8"))
except (FileNotFoundError, UnicodeDecodeError, json.decoder.JSONDecodeError):
    with open(DICEPATH, 'w') as file:
        json.dump([], file, ensure_ascii=False, indent=4)

# primary font of the application
MAINFONT = ("Arial", 20)
# bold for showing selected die 
MAINFONTBOLD = ("Arial", 20, "bold")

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
# (both types have the name attribute)
DIE_ATTR = {INTERVAL_TYPE: [MIN, MAX, STEP], LIST_TYPE: [LIST]}
LABELS = "labels"

# positions of widgets on item row (it goes die name label , roll label, roll button, edit button, delete button)
DIE_LABEL_POS  = 0 # position of the die name label
ROLL_LABEL_POS = 1 # position of the roll label 

# default value for step is 1, for everything else default is blank
DEFAULT_STEP = 1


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

# widgets for adding and editing dice (name, min, max, step, list)
# in case of editing, it starts with the existing die attributes
def create_add_edit_widgets(listGUI, top, dice, die_pos=None, die_name_label=None):
    # all labels for adding/editing dice that change based on die type are placed directly into the vector corresponding to the type
    # as opposed to the actual entries from where the values need to be extracted, the labels only need to be grid_remove'd and grid'ed
    add_edit_widgets = {INTERVAL_TYPE: {LABELS: []}, LIST_TYPE: {LABELS: []}}

    die = dice[die_pos] if die_pos is not None else None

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
    # setting 1 as default step
    else:
        die_step.insert(0, DEFAULT_STEP)
    add_edit_widgets[INTERVAL_TYPE][STEP] = die_step

    # binding up arrow key to return to previous attribute entry
    # binding down arrow key and enter to move to the next attribute entry
    # switch_die_type does it for the die_name entry (it needs to change between die_max and die_list)
    die_min.bind("<Up>", lambda _: die_name.focus_set())
    die_min.bind("<Down>", lambda _: die_max.focus_set())
    die_min.bind("<Return>", lambda _: die_max.focus_set())
    die_max.bind("<Up>", lambda _: die_min.focus_set())
    die_max.bind("<Down>", lambda _: die_step.focus_set())
    die_max.bind("<Return>", lambda _: die_step.focus_set())
    die_step.bind("<Up>", lambda _: die_max.focus_set())
    die_step.bind("<Down>", lambda _: save_die(listGUI, top, dice, add_edit_widgets, die_pos, die_name_label))
    die_step.bind("<Return>", lambda _: save_die(listGUI, top, dice, add_edit_widgets, die_pos, die_name_label))

    label = Label(top, text="List", font=MAINFONT)
    label.grid(column=0, row=1, sticky=NE)
    add_edit_widgets[LIST_TYPE][LABELS].append(label)
    die_list = Text(top, width=15, height=6, font=MAINFONT)
    die_list.grid(column=1, row=1, sticky=N)
    # editing, adding existing data
    if die and LIST in die: 
        die_list.insert(END, "\n".join(die[LIST]))
    add_edit_widgets[LIST_TYPE][LIST] = die_list

    # binding control+up arrow key to focus on die_name
    # and control+down arrow key to save_die
    die_list.bind("<Control-Up>", lambda _: die_name.focus_set())
    die_list.bind("<Control-Down>", lambda _: save_die(listGUI, top, dice, add_edit_widgets, die_pos, die_name_label))

    return add_edit_widgets

# switching die type when adding/editing die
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

    # binding enter on die_name entry to the first type attribute
    next_entry = widgets[current_type][DIE_ATTR[current_type][0]]
    widgets[NAME].bind("<Return>", lambda _: next_entry.focus_set())
    widgets[NAME].bind("<Down>", lambda _: next_entry.focus_set())

    # setting focus to name
    widgets[NAME].focus_set()

# function for creating the add/edit menu
def add_edit_die(listGUI: TkinterListGUI, dice, die_pos=None, die_name_label=None):
    top = Toplevel()
    top.geometry("520x450")
    top.resizable(False, False)

    # unbinding stupid tab feature for cycling through buttons
    top.bind("<Tab>", lambda _: "break") # dont ask me why it specifically has to be "break"

    # setting icon
    top.iconbitmap(f"{DATAPATH}/icon.ico")

    if die_pos is None:
        top.title("Add new die")
    else:
        top.title("Edit die")

    for column in range(3):
        top.columnconfigure(column, weight=1)

    for row in range(5):
        top.rowconfigure(row, weight=1)

    # die = dice[die_pos] if die_pos is not None else None
    add_edit_widgets = create_add_edit_widgets(listGUI, top, dice, die_pos, die_name_label)
    # starting with interval if die has not been provided (when adding a new die) or die type is interval (and therefore MIN property is present)
    add_edit_widgets[TYPE] = LIST_TYPE if die_pos is None or MIN in dice[die_pos] else INTERVAL_TYPE

    # running the swith once, so that only the current type property entries are displayed
    # since this function switches, we start with the opposite type
    switch_die_type(add_edit_widgets)

    # cancel, switch type, and edit buttons
    Button(top, command=lambda: cancel_die(top, dice, add_edit_widgets, die_pos), text="Cancel", font=MAINFONT).grid(column=0, row=4)
    Button(top, command=lambda: switch_die_type(add_edit_widgets), text="Switch Type", width=10, font=MAINFONT).grid(column=1, row=4)
    Button(top, command=lambda: save_die(listGUI, top, dice, add_edit_widgets, die_pos, die_name_label), text="Save", font=MAINFONT).grid(column=2, row=4)

    # binding esc and ctrl+c to cancel
    top.bind("<Escape>", lambda _: cancel_die(top, dice, add_edit_widgets, die_pos))
    top.bind("<Control-c>", lambda _: cancel_die(top, dice, add_edit_widgets, die_pos))
    top.bind("<Control-C>", lambda _: cancel_die(top, dice, add_edit_widgets, die_pos))

    # binding ctrl+t and left/right arrow keys to switch type
    top.bind("<Control-t>", lambda _: switch_die_type(add_edit_widgets))
    top.bind("<Control-T>", lambda _: switch_die_type(add_edit_widgets))
    top.bind("<Control-Left>", lambda _: switch_die_type(add_edit_widgets))
    top.bind("<Control-Right>", lambda _: switch_die_type(add_edit_widgets))

    # binding ctrl+s to save 
    top.bind("<Control-s>", lambda _: save_die(listGUI, top, dice, add_edit_widgets, die_pos, die_name_label))
    top.bind("<Control-S>", lambda _: save_die(listGUI, top, dice, add_edit_widgets, die_pos, die_name_label))

# function for canceling add/edit
def cancel_die(top, dice, widgets, die_pos=None):
    # for each attribute:
    # if adding, check if it's been changed from default (step is 1, everything else is empty)
    # if editing, check if it's been changed from the existing die if the attribute is of the existing die's type
    #             OR check if it's been changed from default if it is of the other type                           
    changed = False

    # when editing, curr_type will be the type of the existing die
    curr_type = None if die_pos is None else INTERVAL_TYPE if MIN in dice[die_pos] else LIST_TYPE

    # first, check name, if it's not blank when adding or not the same when editing
    name = widgets[NAME].get()
    if (curr_type is None and (name and not name.isspace())) or (curr_type is not None and name != dice[die_pos][NAME]):
        changed = True

    # then check by attributes of type
    # check BOTH types for changes from default/existing die
     
    # first, interval
    for attr in DIE_ATTR[INTERVAL_TYPE]:
        attr_val = widgets[INTERVAL_TYPE][attr].get()

        # adding or editing a list die
        if curr_type in [None, LIST_TYPE]:
            # attribute is not step, check if blank
            if attr != STEP:
                if (attr_val and not attr_val.isspace()):
                    changed = True

            # attribute is step, check if it's not "1" (easier to check by changing int to string than vice-versa)
            elif attr_val != str(DEFAULT_STEP):
                changed = True

        # editing an interval die, simply check against the existing die
        # again, easier to transform dice attribute to string than vice-versa
        else:
            if attr_val != str(dice[die_pos][attr]):
                print(attr_val)
                print(str(dice[die_pos]))
                changed = True

    # then, list
    die_list = widgets[LIST_TYPE][LIST].get("1.0","end-1c").split("\n")

    # for adding or editing an interval die, check if list is empty
    # ignore empty elements in list
    if curr_type in [None, INTERVAL_TYPE]: 
        if [elem for elem in die_list if elem and not elem.isspace()]:
            changed = True

    # editing a list die, check if list is not identical to existing one
    elif die_list != dice[die_pos][LIST]:
        changed = True
            
    # if any of the conditions above are True, then die attributes have been changed
    # and the cancel question is shown, otherwise question is skipped
    if changed:
        # question for adding
        if die_pos is None and not askyesno("Cancel adding", "Cancel the creation of new die?", parent=top):
            return

        # question for editing
        if die_pos is not None and not askyesno("Cancel editing", "Cancel changes to existing die?", parent=top):
            return

    top.destroy()

# function for saving add/edit
def save_die(listGUI: TkinterListGUI, top, dice, widgets, die_pos=None, die_name_label=None):
    die = {NAME: widgets[NAME].get()}

    # not accepting blank die name
    if not die[NAME] or die[NAME].isspace():
        showerror("Input error", "Name cannot be blank.", parent=top)
        return

    if widgets[TYPE] == INTERVAL_TYPE:
        try:
            for attr in DIE_ATTR[INTERVAL_TYPE]:
                # first try as integer
                try:
                    die[attr] = int(widgets[INTERVAL_TYPE][attr].get())
                # then as float
                # if this fails, the format of the attribute is wrong
                except ValueError:
                    die[attr] = float(widgets[INTERVAL_TYPE][attr].get())

        except ValueError:
            # one of the attributes is not a number
            for attr in DIE_ATTR[INTERVAL_TYPE]:
                if attr not in die:
                    showerror("Input error", f"{attr.capitalize()} value must be a number.", parent=top)
                    return

        # max must be higher than min
        if die[MAX] <= die[MIN]:
            showerror("Input error", f"Max value must be higher than Min value.", parent=top)
            return

        # step must be positive
        if die[STEP] <= 0:
            showerror("Input error", f"Step value must be strictly positive.", parent=top)
            return

        # step must be equal or lower to max - min, to have at least two distinct values in the interval
        if die[MAX] - die[MIN] < die[STEP]:
            showerror("Input error", f"Difference between Max and Min must be higher than Step.", parent=top)
            return

    else:
        die[LIST] = widgets[LIST_TYPE][LIST].get("1.0","end-1c").split("\n")

        # only allowing list with two or more distinct items (to avoid potential future issues)
        if len(die[LIST]) < 2 or all(item == die[LIST][0] for item in die[LIST]):
            showerror("Input error", "List must contain at least two distinct items.", parent=top)
            return

        if any((not item or item.isspace() for item in die[LIST])):
            if not askyesno("Empty item", "List includes empty item, do you want to save die?", parent=top, icon=WARNING):
                return

    # asking before saving
    # when editing, only ask when something has actually changed
    if die_pos is None or dice[die_pos] != die:
        save_quest = "Save die?" if die_pos is None else "Save new configuration for die?"
        if not askyesno("Save item", save_quest, parent=top):
            return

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

# function for rolling a die
def roll_die(label, die):
    # interval-type die
    if MIN in die:
        # for the sake of simplicity, we take the amount of steps from Min to Max, with one step equal to Step
        # and that way, we multiply a random number of steps (smaller or equal to the number of steps to Max) 
        # with Step, and add it to Min, to obtain a random value between Min and Max
        interval = (die[MAX] - die[MIN]) // die[STEP]

        # calculating the maximum number of decimal places between Min, Max, and Step
        # there is no need for a higher precision
        max_decimals = 0
        for attr in DIE_ATTR[INTERVAL_TYPE]:
            attr_str = str(die[attr])
            if '.' in attr_str and max_decimals < len(attr_str[attr_str.find('.')+1:]):
                max_decimals = len(attr_str[attr_str.find('.')+1:])

        value = die[MIN] + die[STEP] * randint(interval + 1)
        # since the value is directly calculated only using Min and Step, if only Max is float, it will still output an int
        # therefore, this is purely for consistency, so that if any of Min, Max and Step are float, so is the roll
        value = float(value) if isinstance(die[MAX], float) else value 

        label.configure(text=str(round(value, max_decimals)))

    # list-type die
    else:
        # a simple choice from the list
        label.configure(text=choice(die[LIST]))

# function for deleting a die
def delete_die(listGUI: TkinterListGUI, dice, die_pos):
    # unfortunately, all widgets have to be recreated when a die is deleted
    # since their position in both the dice list and the list of widget lists have changed
    if askyesno(f"Delete", f"Delete '{dice[die_pos][NAME]}'?"):
        del dice[die_pos]
        listGUI.changeItemsWidgets(deleteItems=range(len(dice) + 1), addItems=[create_die_widgets(listGUI, dice, die_pos) for die_pos in range(len(dice))])

        # saving changes
        with open(DICEPATH, 'w') as file:
            json.dump(dice, file, ensure_ascii=False, indent=4)


# direction = -1 -> previous die (up)
# direction = +1 -> next die (down)
# direction =  0 -> first die on page 
# sending selected position as a vector of one to pass by reference
def change_selected_die(selected_pos, listGUI: TkinterListGUI, dice_widgets, indexes, dice, direction=0):
    # guard for no dice added yet
    if not dice_widgets:
        return

    curr_pos = selected_pos[0]
    
    # deselecting current die 
    dice_widgets[curr_pos][DIE_LABEL_POS].configure(font=MAINFONT)

    # calculating new position
    if direction == 0:
        new_pos = 0
    else:
        new_pos = curr_pos + direction
        # going up from first cycles back to last
        if new_pos < 0:
            new_pos = len(dice_widgets) - 1
        # going down from last cycles back to first
        if len(dice_widgets) - 1 < new_pos:
            new_pos = 0

    # selecting new die
    selected_pos[0] = new_pos
    dice_widgets[new_pos][DIE_LABEL_POS].configure(font=MAINFONTBOLD)

    # rebinding space, enter, and delete keys to roll, edit, and delete selected die
    listGUI.getRoot().bind("<space>", lambda _: roll_die(dice_widgets[new_pos][ROLL_LABEL_POS], dice[indexes[new_pos]]))
    listGUI.getRoot().bind("<Return>", lambda _: add_edit_die(listGUI, dice, die_pos=indexes[new_pos], die_name_label=dice_widgets[new_pos][DIE_LABEL_POS]))
    listGUI.getRoot().bind("<Delete>", lambda _: delete_die(listGUI, dice, die_pos=indexes[new_pos]))

# reconfiguring die selection when changing page or die gets added/deleted
def set_die_selection(listGUI: TkinterListGUI, dice_widgets, indexes, dice):
    # unselecting all dice name labels
    for widgets in dice_widgets:
        widgets[DIE_LABEL_POS].configure(font=MAINFONT)

    # using a vector to pass by reference
    selected_pos = [0]

    # selecting die in position 0
    change_selected_die(selected_pos, listGUI, dice_widgets, indexes, dice)

    # rebinding up and down arrows with the new selected_pos (die name labels)
    listGUI.getRoot().bind("<Up>", lambda _: change_selected_die(selected_pos, listGUI, dice_widgets, indexes, dice, -1))
    listGUI.getRoot().bind("<Down>", lambda _: change_selected_die(selected_pos, listGUI, dice_widgets, indexes, dice, +1))


def main():
    dice = json.load(open(DICEPATH, encoding="utf-8"))

    listGUI = TkinterListGUI(rootGeometry="750x600", rootTitle="Dice Roller", addFunction=lambda listGUI: add_edit_die(listGUI, dice), addText="Add new die", 
                             itemsShown=4, columnNo=5, onPageChange=lambda listGUI, dice_widgets, indexes: set_die_selection(listGUI, dice_widgets, indexes, dice), 
                             unbindTab=True, iconPath=f"{DATAPATH}/icon.ico")

    listGUI.mainloop([create_die_widgets(listGUI, dice, die_pos) for die_pos in range(len(dice))])


if __name__=="__main__":
    main()