#imports
from pynput.keyboard import Key, Controller
import time
import config
kboard = Controller() #our controller for the keyboard

def typeChar(codeStr: str):
    for i in range(0, len(codeStr)):
        #focus on newlines and tabs first
        if codeStr[i] == '\n':
            kboard.tap(Key.enter)
            time.sleep(.01)
        elif codeStr[i] == '\t':
            kboard.tap(Key.tab)
            time.sleep(.01)
        else:
            kboard.tap(codeStr[i])
            time.sleep(.01)
            



def writeCode(settings: dict):
    settings = config.getConfig(settings)

    

    if settings["editor"] in settings["supEditors"]:
        if settings["autoIndent"] == True:
            typeChar("#include <iostream>\nusing namespace std; \n\n\nint main() {\n\treturn 0;")
        else:
            typeChar("#include <iostream>\nusing namespace std; \n\n\nint main() {\nreturn 0;")
    elif settings["editor"] not in settings["supEditors"] and settings["autoIndent"] == False:
        print("Your configuration file indicates that you're not running lazyCPP with a supported editor. LazyCPP will work, however unexpected behaviours may occur (i.e. unnecessary tabs).")
        typeChar("#include <iostream>\nusing namespace std; \n\n\nint main() {\nreturn 0;\n}")
    else:
        print("Your configuration file indicates that you're not running lazyCPP with a supported editor. LazyCPP will work, however unexpected behaviours may occur (i.e. unnecessary tabs).")
        typeChar("#include <iostream>\nusing namespace std; \n\n\nint main() {\n\treturn 0;\n}")




def main():
    settings = {}

    print('There is a 5 second delay to let you change programs.')
    time.sleep(5)
    writeCode(settings)
    

main()