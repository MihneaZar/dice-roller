# Dice Roller
A simple graphic interface for creating and rolling dice. <br>
Run with ```python dice_roller.py```.

## Utilising Dice Roller
Utilising the Dice Roller application should (hopefully) be simple enough. <br>
There are two main menus which will be described in the next two sections: the Main Menu and the Add/Edit Menu.

### Dice Roller Main Menu
Naturally, the "Add new die" button will bring up the menu to add a new die to the list (that menu is explained just bellow this part). <br>
The dice will be displayed on multiple pages if one page is not enough, and in that case, the ```<``` and ```>``` buttons will appear at the bottom left and bottom right of the page, allowing to move back and forth through the pages of dice. <br>
Finally, for each die, its name will be displayed alongside three buttons: 
- ```Roll``` -> will roll the die and display the result right next to the name of the die; 
- ```Edit``` -> will open the Edit Menu for the respective die;
- ```x``` -> will delete the die (first asking to confirm deletion). 

By default, the application will have a d6, a d20, and a True or False die. <br> 

### Add/Edit Menu
Adding and editing dice work exactly the same. Adding one will place it at the end of the list, and editing one will change the selected die. <br>
The first entry in the menu is for the name of the die. It allows any name that isn't blank, and there can be any number of repeats of the same die name in the list. <br>
Depending on the type of die, different input fields (other than the name, which stays the same) will be displayed. <br>
There are two types of die: interval and list. To switch between types, click the ```Switch Type``` button in the Add/Edit Menu. <br>
To save the new die or the changes to an existing die, click the ```Save``` button. <br>
To close the menu without saving, click ```Cancel```.

#### Interval die
The interval die has a minimum value, a maximum value, and a step. <br>
The Add/Edit Menu for the interval die has one entry for each of the three attributes. <br> <br>
Rolling this type of die will yield a result between the minimum and the maximum values that is a random multiple of the step away from the minimum, including the minimum and the maximum values themselves. <br> 
For example, if Min is 2, Max is 10, and Step is 3, the die will roll a 2, a 5, or an 8. Note that Max will never be rolled if the difference between Max and Min is not a multiple of Step. In the example given, the actual maximum possible roll is 8. <br><br>
Min and Max can be any two numbers, including negatives and non-integers, as long as Max is higher than Min and the difference between them is higher or at least equal to Step — so that there are at least two rollable values. <br>
Step must be a positive number (Step > 0), but can be a non-integer. By default, Step is 1, as it is for a d6 or a d20.<br><br>
The result will be shown as an integer if Min, Max, and Step are all integers. Otherwise, it will have decimals.

#### List die
The list die is even simpler than the interval die: it just has a list of possible rolls. <br>
The Add/Edit Menu for the list die has one multi-line entry, where each line represents one possible roll, with equal chances between all lines. <br><br>
The only constraint is that at least two different character strings must be entered, so that there are at least two rollable values. <br><br>
The strings can be blank, can include spaces and any other characters, and can be repeated — notably, repeating strings increases the odds of them getting picked. For example, if the strings are ```I win!```, ```I win!```, ```I win!```, ```I lose!```, ```I lose!```, ```Draw!```, and ```Draw!```:
- ```I win!``` will have a 3 in 7 chance of rolling;
- ```I lose!``` and ```Draw!``` will both have a 2 in 7 chance.

## Additional Information
Only tested on Windows 11.

-------------------------------------------------------------------------

*Copyright (c) 2026 Mihnea Bogdan Zarojanu*