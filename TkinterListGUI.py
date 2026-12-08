from typing import Callable, NoReturn, Union
from tkinter import Tk, Widget, Button
from tkinter.font import Font

class TkinterListGUI:
    """Class for a Tkinter interface allowing interactions with a list of items.
    One item represents one row in the interface, with its own list of widgets (for things like deleting, editing, and interacting with it).
    Each item can have any number of any types of widgets. The widgets (such as Buttons, Labels, and Texts) are given as a list of lists.
    Each sublist represent a list item.
    """

    def __init__(self, root: Tk = None, rootGeometry: str = "1500x800", resizeable: Union[bool, tuple[bool, bool]] = True, rootTitle: str = "Tkinter List GUI", 
                 addFunction: Callable[[], NoReturn] = None, onPageChange: Callable[[list[list[Widget]], list[int]], NoReturn] = None, unbindTab: bool = False, 
                 addText: str = '+', itemsShown: int = 3, columnNo: int = 4, buttonFont: Font = ("Arial", 20), iconPath: str = None):
        """Initializes Tkinter interface.

        Important Notes:
            - changing widget properties through the configure function or with Tkinter variables automatically updates what is shown in the GUI 
              (e.g. changing the text of a Label with label.configure(text=new_text) will change the actual displayed text to new_text, if the label is currently displayed;
            - this interface does not add the delete button for the items, and the class does not implement the adding/editing interface;
            - !! when deleting an item (or more), calling changeItemsWidgets with the deleteItems parameter as the index (or list of indexes) of the removed item(s),
              the function will also destroy the widgets of the deleted item(s); this is important so as to avoid memory leaks.

        Args:
            root (Tk): if it's already been created, the root window can be given as a parameter, instead of having to destroy it and create a new one.
                       This can be used to recreate the TkinterListGUI object with a different configuration.

            rootGeometry (str): the size of the root window, provided as string, for the Tk.geometry function.
                                By default, 1500x800.
            
            resizeable (bool | (bool, bool)): whether the root window can be resized by user.
                                              If touple, the first value is applied to width, and the second to height.
                                              If bool, the value is applied to both dimensions.
                                              By default, both width and height are resizeable.

            rootTitle (str): title for the root window.

            addFunction((TkinterListGUI) -> NoReturn): the function for adding a new item to the list when the '+' button is pressed.
                                                       If None, the '+' button will not be added to the interface.
                                                       If not None, it will be called when the '+' button is pressed (or when '=' is typed on keyboard).
                                                       The function takes a TkinterListGUI object as an argument, since when a new item is added to the list,
                                                       changeItemsWidgets should be called to update the GUI's list of widgets.

            onPageChange ((TkinterListGUI, list[list[Widget]], list[int]) -> 
                         NoReturn): if provided, when the items on the current page displayed are changed, it will run this function.
                                    The function will be provided the TkinterListGUI object, the list of items currently displayed, and the list of the item indexes. 
                                    This can be used for things like setting key bindings or focus on a specific widget, depending on their position on the page.

            unbindTab (bool): by default, Tkinter allows cycling through all the buttons in the window with the Tab key (to be 'clickable' with Space).
                              If allowing full keyboard control through separate binds, this feature is unnecessary.
                              Therefore, setting unbindTab to True will overwrite this Tab bind for the root window. 

            addText (str): the text to be displayed for the '+' (add item) button.
                           By default, '+'.
                                                       
            itemsShown (int): the number of items to be shown at a time in the GUI.
                              By default, 3.

            columnNo (int): the number of columns that the root window will be split into.
                            This should be the maximum expected number of columns for any of the items in the list.
                            By default, 4.

            buttonFont (Font): the tkinter.font.Font for the '+', '<', and '>' buttons (add item, previous page, next page).

            iconPath (str): path to icon for the application.

        Returns:
            TkinterListGUI object.
            
        """

        # transforming resizeable given as bool into (bool, bool), since that is what root.resizeable expects
        resizeable = (resizeable, resizeable) if isinstance(resizeable, bool) else resizeable

        # setting root window configuration
        # only create root if it has not been provided
        if root is None:
            root = Tk()
        root.geometry(rootGeometry)
        root.resizable(resizeable[0], resizeable[1])
        root.title(rootTitle)

        # setting internal properties
        self._root = root
        self._itemsWidgets = []         # starting with an empty list of item widgets
        self._addFunction = addFunction
        self._addText = addText
        self._itemsShown = itemsShown
        self._firstItemShown = 0         # the index of the first item currently shown in the GUI
        self._buttonFont = buttonFont
        self._onPageChange = onPageChange

        if iconPath:
            # try to avoid crashing just for icon
            try:
                root.iconbitmap(iconPath)
            # to be used in debugging
            except Exception as e:
                print(str(e))

        # setting root grid
        # this splits the root window into rows of equal height: one for each item, and one for the '<' and '>' buttons (previous and next page)
        for row in range(itemsShown + 1):
            root.rowconfigure(row, weight=1)

        # additional row for the '+' button (adding new item)
        if addFunction:
            # +2 since +1 was already added for the '<' and '>'
            # since this just configures the height of the rows, the order does not matter
            root.rowconfigure(itemsShown+2, weight=1)

        # this splits the root window into columns of equal width
        for column in range(columnNo): 
            root.columnconfigure(column, weight=1)

        # creating the '+' button, if addFunction is not None
        if addFunction:
            self._addButton = Button(text=addText, command=lambda: addFunction(self), font=buttonFont)
        else:
            self._addButton = None

        # creating the '<' and '>' buttons
        self._prevPage = Button(text='<', command=lambda: self._changePage(-1), font=buttonFont)
        self._nextPage = Button(text='>', command=lambda: self._changePage(+1), font=buttonFont)

        # binding escape to exit
        root.bind("<Escape>", lambda _: root.destroy())
        # unbinding tab cycling through buttons in root window
        if unbindTab:
            root.bind("<Tab>", lambda _: "break") # dont ask me why it specifically has to be "break"

        # binding '='/ctrl+n, arrow left, arrow right to the '+', '<', and '>' functions
        if addFunction:
            root.bind('=', lambda _: addFunction(self))
            root.bind('+', lambda _: addFunction(self)) # just in case
            root.bind("<Control-n>", lambda _: addFunction(self))
            root.bind("<Control-N>", lambda _: addFunction(self)) # for capslock
        root.bind("<Left>", lambda _: self._changePage(-1))
        root.bind("<Right>", lambda _: self._changePage(+1))

        # calculating the row at which the '<' and '>' should be displayed
        changePageRow = itemsShown
        if addFunction:
            changePageRow += 1

        # placing the '<' and '>' buttons
        # since they will always exist in the same position, they can be hidden with grid_remove and reshown with grid() (no parameters)
        # this way, there is no need to retain the row they appear on or the number of columns as class properties
        self._prevPage.grid(column=0, row=changePageRow)
        self._nextPage.grid(column=columnNo - 1, row=changePageRow)
        
    def getRoot(self):
        """Returns the Tkinter root window object (Tk), needed to create Widgets inside it.

        """
        return self._root

    def changeItemsWidgets(self, addItems: Union[list[Widget], list[list[Widget]]] = [], deleteItems: Union[int, list[int]] = [], changePage=True):
        """Add or remove items from the GUI list.
        An item is represented by a list of Widgets.
        The function first deletes the items at the indexes provided by deleteItems, after destroying their Widgets, to avoid memory leaks.
        Then, the new items (lists of Widgets) provided by addItems are added.

        Args:
            addItems (list[Widget] | list[list[Widget]]): a singular item or a list of items to be added.
                                                          One item represents a list of Widgets. 

            deleteItems (int | list[int]): the index or list of indexes of the item(s) to delete.

            changePage (bool): set this to False to avoid changing the page of items when items are added.
        
        """

        # starting with the current list of items
        newItemsWidgets = [item for item in self._itemsWidgets]


        # deleting deleteItems indexes
        # transforming singular index into list of one index for simplicity
        if isinstance(deleteItems, int):
            deleteItems = [deleteItems]

        # sorted and reverse=True to be able to remove multiple indexes without issues
        for index in sorted(deleteItems, reverse=True):
            for widget in self._itemsWidgets[index]:
                widget.destroy()

            del newItemsWidgets[index]


        # adding addItems items
        # transforming singular item into list of one item for simplicity
        if addItems and isinstance(addItems[0], Widget):
            addItems = [addItems]

        # simply adding the new items
        newItemsWidgets += addItems

        # potentially changing the page
        newFirstItem = self._firstItemShown
        
        # if changePage is True and items were only added (not deleted), 
        # or all items on the last page were deleted,
        # the GUI moves to the last page of items (otherwise it stays the same)
        if (addItems and changePage and not deleteItems) or (newItemsWidgets and len(newItemsWidgets) - 1 < newFirstItem):
            newFirstItem = (len(newItemsWidgets) - 1) // self._itemsShown * self._itemsShown

        # displaying new item widgets
        self._displayListGUI(newItemsWidgets=newItemsWidgets, newFirstItem=newFirstItem)

        # changing internal list of items to new list and index of first item shown
        self._itemsWidgets = newItemsWidgets
        self._firstItemShown = newFirstItem


    def mainloop(self, itemsWidgets: list[list[Widget]] = None):
        """Runs the Tkinter mainloop function.
        Once this function is called, the GUI is displayed. 
        The Tkinter mainloop function is blocking, so any configuration should be done beforehand.

        Args:
            itemWidgets(list[list[Widget]]): each sublist represents the list of Widgets of an item.
                                             If provided, it will also run the changeItemsWidgets function.

        """
        if itemsWidgets is not None:
            self.changeItemsWidgets(itemsWidgets, changePage=False)
        
        self._root.mainloop()


    def _changePage(self, direction: int):
        """Changes the page of displayed items in the list, for the '<' and '>' buttons.

        Args:
            direction (int): -1 if going to the previous page, +1 if going to the next page.
        
        """

        newFirstItem = self._firstItemShown + direction * self._itemsShown

        # testing that the index is valid, just in case
        if 0 <= newFirstItem and newFirstItem < len(self._itemsWidgets):
            self._displayListGUI(newFirstItem=newFirstItem)

            self._firstItemShown = newFirstItem

    def _displayListGUI(self, newItemsWidgets: list[list[Widget]] = None, newFirstItem: int = None):
        """Function that displays the current page of items (including the '+', '<', and '>' buttons).
        If newItemsWidgets is provided, the previous widgets are hidden, and the new ones are displayed.
        If newFirstItem is provided, the widgets starting from the previous first item are hidden, and the ones from the new first item are displayed (for changing pages).
        Otherwise, it just displays the widgets in self._itemWidgets.

        There should be no reason to call this function directly. Instead, utilise changeItemsWidgets when items are added or deleted.
    
        Args:
            newItemsWidgets (list[list[Widget]]): each sublist represents the list of Widgets of an item.

            newFirstItem (int): new position of the first item in the displayed page.

        """

        # if newItemsWidgets has not been provided, treating the current item widgets as the new ones
        if newItemsWidgets is None:
            newItemsWidgets = self._itemsWidgets

        # if newFirstItem has not been provided, treating the current first item as the new one
        if newFirstItem is None:
            newFirstItem = self._firstItemShown

        # hiding currently visible items
        for item in self._itemsWidgets[self._firstItemShown:self._firstItemShown + self._itemsShown]:
            for widget in item:
                if widget.winfo_exists():
                    widget.grid_forget()


        # treating the '+', '<', and '>' buttons
        # '+' might change position, so grid_forget is used
        # '<' and '>' remain in the same position (but may become hidden/unhidden), so grid_remove is used
        if self._addButton:
            self._addButton.grid_forget()
        self._prevPage.grid_remove()
        self._nextPage.grid_remove()

        # at least on the second page of items 
        if 0 <= newFirstItem - self._itemsShown:
            self._prevPage.grid()

        # at most on the second to last page of items
        if newFirstItem + self._itemsShown < len(newItemsWidgets):
            self._nextPage.grid()

        # '+' is displayed on the row after the last shown item
        if self._addButton:
            # max in case itemsWidgets is empty
            row = max(min(self._itemsShown, len(newItemsWidgets) - newFirstItem), 0)
            self._addButton.grid(column=0, row=row)


        # treating item widgets
        # presuming _firstItemShown (or newFirstItem if provided) is valid
        for row in range(self._itemsShown):
            if len(newItemsWidgets) <= newFirstItem + row: # on last page and it has less than _itemsShown widgets 
                break

            item = newItemsWidgets[newFirstItem + row]
            for column in range(len(item)): 
                widget = item[column]

                # displaying the widget
                widget.grid(column=column, row=row)


        # onPageChange provided from outside this class, for things like updating key bindings and setting focus
        if self._onPageChange:
            lastItem = min(newFirstItem + row + 1, len(newItemsWidgets))
            self._onPageChange(self, newItemsWidgets[newFirstItem:lastItem], range(newFirstItem, lastItem))