Full explanations are in README repo.

You can use the existing dice_roller.exe, but since the --onefile option was used, it loads somewhat slower.
Otherwise, use (preferably) Auto Py to Exe (https://pypi.org/project/auto-py-to-exe) or PyInstaller (https://pypi.org/project/pyinstaller) to create the executable from the Python file.

If using Auto Py to Exe, go to Settings/"Import Config from JSON File" and select the exe.json from this folder, then set the script location to the absolute path of the dice_roller.py.

If using PyInstaller, the command is:
pyinstaller --noconfirm --onedir --windowed --hidden-import "TkinterListGUI" "path\to\dice_roller.py"

Both Auto Py to Exe and PyInstaller will create the output directory in the folder that they are run from.
