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