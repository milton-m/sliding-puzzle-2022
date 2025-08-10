from random import randint

bräde = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
    [13, 14, 15, 0]
]

def rita_bräde():
    for rad in bräde:
        for kolumn in rad:
            if kolumn in range(0, 10):
                if kolumn != 0:
                    print(kolumn, end = "  ")
                else:
                    print(end = "   ")
            else:
                print(kolumn, end = " ")
        print()
        print()

def plats_byte(koordinat):
    for rad in range(len(bräde)):
        for kolumn in range(len(bräde[rad])):
            if bräde[rad][kolumn] == 0:
                tom = [rad, kolumn]
    if abs(koordinat[0]-tom[0]) == 1 and koordinat[1]-tom[1] == 0\
       or koordinat[0]-tom[0] == 0 and abs(koordinat[1]-tom[1]) == 1:
        bräde[koordinat[0]][koordinat[1]], bräde[tom[0]][tom[1]]\
                                           = bräde[tom[0]][tom[1]], bräde[koordinat[0]][koordinat[1]]
        return True
    else:
        return False

bland_flytt = 0
while bland_flytt < 5:
    koord = [randint(0,3), randint(0,3)]
    if plats_byte(koord):
        bland_flytt += 1

kör = True
flytt = 0
while kör:
    rita_bräde()
    
    koord = input("Ange ett flyttbart tal: ")
    if koord.isdigit(): # alla tecken är siffror
        koord = int(koord)
        if koord in range(0,16):
            for rad in range(len(bräde)):
                for kolumn in range(len(bräde[rad])):
                    if bräde[rad][kolumn] == koord:
                        koord = [rad, kolumn]
            if plats_byte(koord):
                flytt += 1
            else:
                print("Talet måste ligga invid den tomma rutan!")
        else:
            print("Talet måste finnas på brädan!")
    else:
        print("Svaret måste enbart bestå av siffror!")

    if bräde == [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 0]]:
        kör = False   

rita_bräde()
print("Du klarade spelet på", flytt, "flyttar!")
input("Tryck retur för att stänga programmet: ")

    

    
    






        
    
        
