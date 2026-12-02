from tkinter import Tk, Label, Button, LEFT, TOP
from tkinter.scrolledtext import ScrolledText


MAIN_FONT = ("Arial", 20)


def main():
    root = Tk()
    root.geometry("1500x800")
    root.title("Dice Roller")

    # configuring grid weights for 3x3 grid
    for i in range(3):
        root.rowconfigure(i, weight=1)
        root.columnconfigure(i, weight=1)

    root.rowconfigure(3 + 1, weight=1)

    for column in range(3):
        for row in range(3):
            Label(root, text="TESTING", font=MAIN_FONT).grid(column=column, row=row)

    # buttons for moving between dice pages, TODO later
    Button(root, text="<", font=MAIN_FONT).grid(column=0, row=4)
    Button(root, text=">", font=MAIN_FONT).grid(column=2, row=4)

    root.mainloop()


if __name__=="__main__":
    main()