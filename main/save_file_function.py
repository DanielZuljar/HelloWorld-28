import os.path

def load():
    file_exists = os.path.isfile('savegame_textgame_challangeweek.txt')  #kijk of .txt al bestaat
    if file_exists:
        file = open('savegame_textgame_challangeweek.txt', 'r')
        level = file.read() #als .txt bestand een level heeft gaat hij hier daar naartoe
        if level == '': #als het bestaat maar leeg is, begint hij bij level 1
            Rivendel_L1()
        file.close()
    else:
        level = 'Rivendel_L1'

    level_picker(level)

def save(s): #save function, 's' gebruikt omdat het kort is
    file = open('savegame_textgame_challangeweek.txt', 'w')
    file.write(s)
    file.close()

def level_picker(level): #stuurt je de goede kant op
    if level == 'Rivendel_L1':
        Rivendel_L1()
    if level == 'Rivendel_L2':
        Rivendel_L2()
    if level == 'done':
        done()
    # hier de rest van de levels in zetten

def Rivendel_L1(): #level 1
    s = 'Rivendel_L1'
    save(s)
    print(F'left right {s}')
    directions = input()
    if directions == 'left':
        Rivendel_L2()
    quit()

def Rivendel_L2(): #level 2
    s = 'Rivendel_L2'
    save(s)
    print(F'left right {s}')
    directions = input()
    if directions == 'left':
        done()

def done(): #eind level voor test
    s = 'done'
    save(s)
    print('you completed the game')

load() #alleen om te testen zonder main
