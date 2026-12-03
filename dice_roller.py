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


from tkinter import Toplevel, Entry, Text, N, E, NE, StringVar, Label, Button, LEFT, TOP
from tkinter.scrolledtext import ScrolledText


MAINFONT = ("Arial", 20)

# type of die
INTERVAL_TYPE = "interval"
LIST_TYPE     = "list"

def switch_die_type(widgets):
    # hiding widgets of current die type
    current_type = widgets["type"]

    for widget in widgets[current_type]:
        widget.grid_remove()

    # switching die type
    current_type = LIST_TYPE if current_type == INTERVAL_TYPE else INTERVAL_TYPE
    widgets["type"] = current_type

    # showing widgets of changed die type
    for widget in widgets[current_type]:
        widget.grid()

def add_die(root):
    top = Toplevel()
    top.geometry("520x450")
    top.resizable(False, False)

    top.title("Add die")

    for column in range(3):
        top.columnconfigure(column, weight=1)

    for row in range(5):
        top.rowconfigure(row, weight=1)

    interval_widgets = []
    list_widgets = []
    widgets = {"type": INTERVAL_TYPE, INTERVAL_TYPE: interval_widgets, LIST_TYPE: list_widgets}

    Button(top, command=lambda: top.destroy(), text="Cancel", font=MAINFONT).grid(column=0, row=4)
    Button(top, command=lambda: switch_die_type(widgets), text="Switch type", width=10, font=MAINFONT).grid(column=1, row=4)
    Button(top, text="Save", font=MAINFONT).grid(column=2, row=4)

    row = 0
    label = Label(top, text="Name", font=MAINFONT).grid(column=0, row=row, sticky=E)
    die_name = Entry(top, width=15, font=MAINFONT)
    die_name.grid(column=1, row=row)

    row = 1
    label = Label(top, text="Min", font=MAINFONT)
    label.grid(column=0, row=row, sticky=E)
    interval_widgets.append(label)
    die_min = Entry(top, width=15, font=MAINFONT)
    die_min.grid(column=1, row=row)
    interval_widgets.append(die_min)

    row = 2
    label = Label(top, text="Max", font=MAINFONT)
    label.grid(column=0, row=row, sticky=E)
    interval_widgets.append(label)
    die_max = Entry(top, width=15, font=MAINFONT)
    die_max.grid(column=1, row=row)
    interval_widgets.append(die_max)

    row = 3
    label = Label(top, text="Step", font=MAINFONT)
    label.grid(column=0, row=row, sticky=E)
    interval_widgets.append(label)
    die_step = Entry(top, width=15, font=MAINFONT)
    die_step.grid(column=1, row=row)
    interval_widgets.append(die_step)

    label = Label(top, text="List", font=MAINFONT)
    label.grid(column=0, row=1, sticky=NE)
    label.grid_remove()
    list_widgets.append(label)
    die_list = Text(top, width=15, height=6, font=MAINFONT)
    die_list.grid(column=1, row=1, sticky=N)
    die_list.grid_remove()
    list_widgets.append(die_list)


def main():
    listGUI = TkinterListGUI(rootTitle="Dice Roller", addFunction=add_die, addText="Add new die")

    listGUI.setItemsWidgets([])

    listGUI.mainloop()


if __name__=="__main__":
    main()