# Dice Roller Implementation
This README describes and explains the technical side of the Dice Roller application. It can be roughly used as a step-by-step for how to create a Tkinter app, with or without the [TkinterListGUI](https://github.com/MihneaZar/TkinterListGUI) interface.

## Dice structure
As mentioned in the main README, the dice are saved in a file named ```dice_roller_data.json``` in the current user's home directory, in the form of a list of data dictionaries. <br>
To be able to have an easier understanding of certain functions in the implementation of Dice Roller, this section describes the structure of the two types of dice: interval and list. <br>
The full explanations of how each type of die roll works can be found in the [main README](./README.md#types-of-die), in the "Utilising Dice Roller" / "Types of die" subsection. 

### Interval die
- Name -> the name of the die that is displayed in the Main Menu;
- Min -> the minimum value of the interval;
- Max -> the maximum value of the interval;
- Step -> the step of the interval. 

Note — the value of the random roll is calculated with the following formula: <br>
```Roll = Min + Step * RandomInteger```, <br>
Where ```RandomInteger``` is an integer between 0 and the number of times Step can be added to Min until it is at most equal to Max. <br>

### List die
- Name -> the name of the die that is displayed in the Main Menu;
- List -> the list of possible rolls.

Note — the roll is randomly selected with ```choice(List)```.

## Dice Roller Functions
This section will expand on each function in ```dice_roller.py```. <br>
The logical flow of the Dice Roller application will be followed, starting with the ```main``` function.

Important note: this project has the ```TkinterListGUI.py``` file which is, indeed, just the ```_TkinterListGUI.py``` file copied over from the [TkinterListGUI repo](https://github.com/MihneaZar/TkinterListGUI/blob/main/TkinterListGUI/_TkinterListGUI.py). It is necessary to have it directly in this project for PyInstaller to be able to produce a working executable (since TkinterListGUI is a custom module). <br>
However, it is preferable to refer to the original ```_TkinterListGUI.py``` file (link [here](https://github.com/MihneaZar/TkinterListGUI/blob/main/TkinterListGUI/_TkinterListGUI.py)) for the comments and type hints, since there are some small discrepancies which may cause confusion. 

### ```main()```
The dice are loaded from the ```dice_roller_data.json``` file. <br>
The parameter details for the ```TkinterListGUI``` constructor (```__init__```) can be found in the comments of the function in the ```_TkinterListGUI.py``` file. There are two parameters that are important to note: ```add_edit_die``` for the ```addFunction``` argument and ```set_die_selection``` for the ```onPageChange``` argument. <br>
The TkinterListGUI ```mainloop``` function takes the dice widgets as its sole parameter and starts the Tkinter ```root.mainloop()``` which runs the GUI. <br><br>
!! Important note: as it is also explained in the [TkinterListGUI README](https://github.com/MihneaZar/TkinterListGUI/blob/main/README.md) and the TkinterListGUI ```mainloop``` comments, the ```itemsWidgets``` argument is a list of lists of Tkinter widgets (```list[list[Widget]]```), where each sublist is comprised of the interactive widgets for one item (in the case of Dice Roller, a die). 

### ```create_die_widgets(listGUI: TkinterListGUI, dice, die_pos)```
This function creates and returns the list of Tkinter widgets for a given die. <br>
There are five widgets for each die: the name label, the roll label, the roll button, the edit button, and the delete button. <br>
The roll button is bound to the function ```roll_die```, which updates the roll label with a new (random) roll value every time the function is called. <br>
The edit button is bound to the ```add_edit_die``` function, which updates the name label every time the die is edited and its name is changed. <br>
The delete button is bound to the ```delete_die``` function. <br>
All five widgets are returned as a list of widgets.