import pygame
import math
from utilities import*
from player import Player
from bullet import Bullet

TS = 64
WS = 10
pygame.init()
clock = pygame.time.Clock()
screen = pygame.display.set_mode((WS*TS ,TS*WS))


myfont = pygame.font.Font("Germania.ttf" , 70)
text = myfont.render("ZOMBIE SURGE!" , True , (0,0,0))
text_rect = text.get_rect()  ##turns text into a rectangle
text_rect.center = (320,100) #

subfont = pygame.font.Font("Germania.ttf" , 40)
subtext = subfont.render("Press Space to begin!" , True , (0,0,0))
subtext_rect = subtext.get_rect()  ##turns text into a rectangle
subtext_rect.center = (320,180) #

quitfont = pygame.font.Font("Germania.ttf" , 40)
quittext = quitfont.render("Press Q to quit" , True , (0,0,0))
quittext_rect = quittext.get_rect()  ##turns text into a rectangle
quittext_rect.center = (320,260) #

#GAME INTRO - just use multiple loops, once on ends you continue to the next
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit_game() ## leave the whole window
        if event.type == pygame.KEYDOWN and event.key == pygame.K_q:
            quit_game()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            running = False
        
    screen.fill((52,145,79))
                   #we put, top left corner of it goes at these cords
    screen.blit(text,(text_rect))
    screen.blit(subtext,(subtext_rect))
    screen.blit(quittext,(quittext_rect))
    pygame.display.flip()



BULLET_SPEED = 8 
player = Player((320,320))
bullets = pygame.sprite.Group()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit_game()
        if event.type == pygame.MOUSEBUTTONDOWN:
            angle = math.radians(player.get_angle(pygame.mouse.get_pos()))
            vx = math.cos(angle)*BULLET_SPEED
            vy = -math.sin(angle)*BULLET_SPEED
            tip_distance = 32
            start_x = player.rect.centerx + tip_distance * math.cos(angle)
            start_y = player.rect.centery - tip_distance * math.sin(angle)
            bullets.add(Bullet((start_x,start_y),vx,vy)) # group update            
        player.handle_event(event)
        
         
    mapp = draw_background()
    player.update()
    bullets.update()
    screen.blit(mapp,(0,0))
    bullets.draw(screen)
    player.draw(screen)
        
    pygame.display.flip()
    clock.tick(60)


