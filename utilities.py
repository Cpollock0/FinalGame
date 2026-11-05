import pygame
import random
TS = 64
WS = 10
MAPTS = 16
MAPWS = 40

def quit_game():
    pygame.quit()  # stops executing code 
    exit(0)  # says to kil the whole application



def draw_background():  #RETURN SURFACE WITH THE BACKGROUND IMAGE
    background = pygame.Surface((WS*TS,WS*TS))
    tilemap = pygame.image.load("tilemapmap.png")
        
    purplegrass = (MAPTS,6*MAPTS, MAPTS, MAPTS)

    for y in range(MAPWS - 3):
        for x in range(MAPWS):
            background.blit(tilemap,(x*MAPTS,y*MAPTS), purplegrass)
        
    
    return background