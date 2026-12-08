import shutil
import os

HOMEPATH = os.path.dirname(os.path.realpath(__file__))
PYPATH   = f"{HOMEPATH}\\dice_roller.py"
DISTPATH = f"{HOMEPATH}\\dist" 
EXEDIR   = f"{DISTPATH}\\dice_roller\\"

# installing  pyinstaller if it's not already installed
os.system("pip install pyinstaller")
# creating exe directory
os.system(f'pyinstaller --noconfirm --onedir --windowed --hidden-import "TkinterListGUI" --icon=data/icon.ico "{PYPATH}"')
# removing _internal directory from homepath if it exists
if "_internal" in os.listdir(HOMEPATH):
    shutil.rmtree(f"{HOMEPATH}\\_internal")
# moving exe and _internal to homepath
shutil.move(f"{EXEDIR}\\dice_roller.exe", f"{HOMEPATH}\\dice_roller.exe")
shutil.move(f"{EXEDIR}\\_internal", f"{HOMEPATH}")
# removing the dist and build directories AND the spec file
shutil.rmtree(DISTPATH)
shutil.rmtree(f"{HOMEPATH}\\build")
os.remove(f"{HOMEPATH}\\dice_roller.spec")