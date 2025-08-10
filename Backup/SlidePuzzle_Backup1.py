import pygame
from random import randint
from copy import deepcopy

ANTAL_RK = 4

RUTSTORLEK = 120
SKÄRMXY = ANTAL_RK*RUTSTORLEK

bräde = [tal for tal in range(1, ANTAL_RK**2)]
bräde.append(0)
bräde = [bräde[i:i+ANTAL_RK] for i in range(0, len(bräde), ANTAL_RK)]
original_bräde = deepcopy(bräde)

pos = [] # Variabel som tar emot musposition

pygame.init()
skärm = pygame.display.set_mode((SKÄRMXY,SKÄRMXY))

text_font = pygame.font.SysFont("times new roman bold", 2*RUTSTORLEK//3)

def rita_bräde():
    skärm.fill((255, 255, 255))
    for rad in range(len(bräde)):
        for kolumn in range(len(bräde[rad])):
            if bräde[rad][kolumn] != 0:
                text = text_font.render(str(bräde[rad][kolumn]), True, (0, 0, 0))
                text_rect = text.get_rect()
                text_rect.center = (RUTSTORLEK//2+kolumn*RUTSTORLEK, RUTSTORLEK//2+rad*RUTSTORLEK)
                
                skärm.blit(text, text_rect)
    pygame.display.flip()
   
##    for rad in bräde:
##        for kolumn in rad:
##            if kolumn in range(0, 10):
##                if kolumn != 0:
##                    print(kolumn, end = "  ")
##                else:
##                    print(end = "   ")
##            else:
##                print(kolumn, end = " ")
##        print()
##        print()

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
    koord = [randint(0, ANTAL_RK-1), randint(0, ANTAL_RK-1)]
    if plats_byte(koord):
        bland_flytt += 1

kör = True
flytt = 0
while kör:
    rita_bräde()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            kör = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            koord = list(pygame.mouse.get_pos())
            koord[0], koord[1] = koord[1]//RUTSTORLEK, koord[0]//RUTSTORLEK
            if plats_byte(koord):
                flytt += 1
    
##    koord = input("Ange ett flyttbart tal: ")
##    if koord.isdigit(): # alla tecken är siffror
##        koord = int(koord)
##        if koord in range(0, ANTAL_RK**2):
##            for rad in range(len(bräde)):
##                for kolumn in range(len(bräde[rad])):
##                    if bräde[rad][kolumn] == koord:
##                        koord = [rad, kolumn]
##            if plats_byte(koord):
##                flytt += 1
##            else:
##                print("Talet måste ligga invid den tomma rutan!")
##        else:
##            print("Talet måste finnas på brädan!")
##    else:
##        print("Svaret får enbart bestå av siffror!")

    if bräde == original_bräde:
        kör = False   

rita_bräde()
print("Du klarade spelet på", flytt, "flyttar!")
input("Tryck retur för att stänga programmet: ")
pygame.quit()

    

    
    






        
    
        
