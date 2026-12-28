import json

def getConfig(nDict: dict) -> dict:
    with open("config.json", "r") as f:
        nDict = json.load(f)

    return nDict

#this function changes both the JSON file and the dictionary in the program, you can also modify the JSON in the config.json file.
def changeSettings(valToChange: str, nValue: str | bool, settingsDict: dict) -> dict:
    print("What value would you like to change?\n1. Your chosen editor")



    #change within the file
    with open("config.json", "w") as f:
        json.dump(settingsDict, f)

    
    return settingsDict

