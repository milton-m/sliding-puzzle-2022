import pygame
from random import randint
from copy import deepcopy
from time import sleep

ANTAL_RK = 4 # 4

RUTSTORLEK = 120 # 120
SKÄRMXY = ANTAL_RK*RUTSTORLEK

SVART = (0, 0, 0)
VIT = (255, 255, 255)
BLÅ = (0, 0, 255)
GULD = (250, 202, 47)
RÖD = (222, 11, 11)

bräde = [tal for tal in range(1, ANTAL_RK**2)]
bräde.append(0)
bräde = [bräde[i:i+ANTAL_RK] for i in range(0, len(bräde), ANTAL_RK)]
original_bräde = deepcopy(bräde)

röda_tal = []   # Listor för vilka tal som ska ha resp. färg på rutorna
vita_tal = []

pos = [] # Variabel som tar emot musposition

pygame.init()
skärm = pygame.display.set_mode((SKÄRMXY,SKÄRMXY))

rut_font = pygame.font.SysFont("times new roman bold", 2*RUTSTORLEK//3)
avkl_font = pygame.font.SysFont("times new roman bold", SKÄRMXY//6)
res_font = pygame.font.SysFont("times new roman bold", SKÄRMXY//3)
rq_font = pygame.font.SysFont("times new roman bold", SKÄRMXY//12)

avkl_text_1 = avkl_font.render("Finished in", True, SVART)
avkl_rect_1 = avkl_text_1.get_rect()
avkl_rect_1.center = (SKÄRMXY//2, SKÄRMXY//5)

avkl_text_2 = avkl_font.render("tries", True, SVART)
avkl_rect_2 = avkl_text_2.get_rect()
avkl_rect_2.center = (SKÄRMXY//2, 3*SKÄRMXY//5)

rq_text = rq_font.render("Press r to restart or q to quit", True, SVART)
rq_rect = rq_text.get_rect()
rq_rect.center = (SKÄRMXY//2, 4*SKÄRMXY//5)

for rad in range(len(bräde)):   # Lägger in talen i röda_tal resp. vita_tal
    for kolumn in range(len(bräde[rad])):
        if (kolumn-rad)%2 == 0:
            röda_tal.append(bräde[rad][kolumn])
        else:
            vita_tal.append(bräde[rad][kolumn])

def blanda_bräde():
    bland_flytt = 0
    while bland_flytt < 100:
        koord = [randint(0, ANTAL_RK-1), randint(0, ANTAL_RK-1)]
        if plats_byte(koord, False):
            bland_flytt += 1

def rita_bräde():
    skärm.fill(SVART)
    for rad in range(len(bräde)):
        for kolumn in range(len(bräde[rad])):
            if bräde[rad][kolumn] != 0:
                if bräde[rad][kolumn] in röda_tal:
                    pygame.draw.rect(skärm, RÖD, (kolumn*RUTSTORLEK, rad*RUTSTORLEK, RUTSTORLEK, RUTSTORLEK))
                else:
                    pygame.draw.rect(skärm, VIT, (kolumn*RUTSTORLEK, rad*RUTSTORLEK, RUTSTORLEK, RUTSTORLEK))
                
                rut_text = rut_font.render(str(bräde[rad][kolumn]), True, GULD)
                rut_rect = rut_text.get_rect()
                rut_rect.center = (RUTSTORLEK//2+kolumn*RUTSTORLEK, RUTSTORLEK//2+rad*RUTSTORLEK)
                
                skärm.blit(rut_text, rut_rect)

def plats_byte(koordinat, animation):
    for rad in range(len(bräde)):
        for kolumn in range(len(bräde[rad])):
            if bräde[rad][kolumn] == 0:
                tom = [rad, kolumn]
    if abs(koordinat[0]-tom[0]) == 1 and koordinat[1]-tom[1] == 0\
       or koordinat[0]-tom[0] == 0 and abs(koordinat[1]-tom[1]) == 1:
        if animation:
            if bräde[koordinat[0]][koordinat[1]] in röda_tal:
                färg = RÖD
            else:
                färg = VIT
            rut_text = rut_font.render(str(bräde[koordinat[0]][koordinat[1]]), True, GULD)
            rut_rect = rut_text.get_rect()
            for hopp in range(1, 10):
                rut_rect.center = (RUTSTORLEK//2+(koordinat[1]+(tom[1]-koordinat[1])*0.1*hopp)*RUTSTORLEK,\
                                   RUTSTORLEK//2+(koordinat[0]+(tom[0]-koordinat[0])*0.1*hopp)*RUTSTORLEK)

                pygame.draw.rect(skärm, SVART, (koordinat[1]*RUTSTORLEK, koordinat[0]*RUTSTORLEK, RUTSTORLEK, RUTSTORLEK))
                pygame.draw.rect(skärm, SVART, (tom[1]*RUTSTORLEK, tom[0]*RUTSTORLEK, RUTSTORLEK, RUTSTORLEK))

                pygame.draw.rect(skärm, färg, ((koordinat[1]+(tom[1]-koordinat[1])*0.1*hopp)*RUTSTORLEK,\
                                              (koordinat[0]+(tom[0]-koordinat[0])*0.1*hopp)*RUTSTORLEK, RUTSTORLEK, RUTSTORLEK))
                                
                skärm.blit(rut_text, rut_rect)

                pygame.display.flip()
                sleep(0.01)
                
        bräde[koordinat[0]][koordinat[1]], bräde[tom[0]][tom[1]]\
                                           = bräde[tom[0]][tom[1]], bräde[koordinat[0]][koordinat[1]]

        return True
    else:
        return False

blanda_bräde()

kör = True
slut_meny = False
flytt = 0
while kör:
    rita_bräde()
    pygame.display.flip()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            kör = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            koord = list(pygame.mouse.get_pos())
            koord[0], koord[1] = koord[1]//RUTSTORLEK, koord[0]//RUTSTORLEK
            if plats_byte(koord, True):
                flytt += 1

    if bräde == original_bräde:
        slut_meny = True

    if slut_meny:
        skärm.fill(VIT)
        res_text = res_font.render(str(flytt), True, BLÅ)
        res_rect = res_text.get_rect()
        res_rect.center = (SKÄRMXY//2, 2*SKÄRMXY//5)

        skärm.blit(res_text, res_rect)
        skärm.blit(avkl_text_1, avkl_rect_1)
        skärm.blit(avkl_text_2, avkl_rect_2)
        skärm.blit(rq_text, rq_rect)

        pygame.display.flip()

        while slut_meny:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    slut_meny = False
                    kör = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        blanda_bräde()
                        flytt = 0
                        slut_meny = False
                    elif event.key == pygame.K_q:
                        slut_meny = False
                        kör = False
                        
pygame.quit()


    




