import pygame
import math
from utilities import*
from player import Player
from bullet import Bullet
from zombie import Zombie
from ammo import Ammo

TS = 64
WS = 10
damage_cooldown = 750
last_damage = 0 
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
 
       
 
#MAIN LOGIC
BULLET_SPEED = 8 
player = Player((320,320))

zombies = pygame.sprite.Group()
ammos = pygame.sprite.Group()
round_count = 1
zombie_count = 8
zombie_speed = 0.4
zombie_damage = 1 

def spawn_zombies(num):
    for i in range(num):
        while True:
            zombiex = random.randint(0, (WS-1)*TS)
            zombiey = random.randint(0, (WS-1)*TS)
            if (zombiex < 100 or zombiex > 450) and (zombiey < 150 or zombiey > 450):
                break
            else:
                continue
        zombies.add(Zombie((zombiex,zombiey),zombie_speed))
        
def spawn_ammo():
    ammox = random.randint(0, (WS-1)*TS)
    ammoy = random.randint(0, (WS-1)*TS)
    ammos.add(Ammo((ammox,ammoy)))        


spawn_zombies(zombie_count)
bullets = pygame.sprite.Group()


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit_game()
        if event.type == pygame.MOUSEBUTTONDOWN and player.ammo > 0:
            angle = math.radians(player.get_angle(pygame.mouse.get_pos()))
            vx = math.cos(angle)*BULLET_SPEED
            vy = -math.sin(angle)*BULLET_SPEED
            tip_distance = 32
            start_x = player.rect.centerx + tip_distance * math.cos(angle)
            start_y = player.rect.centery - tip_distance * math.sin(angle)
            bullets.add(Bullet((start_x,start_y),vx,vy)) # group update
            player.ammo -= 1
        player.handle_event(event)
        
        if len(zombies) == 0:
            round_count += 1
            zombie_count += 1
            zombie_speed += 0.05
            zombie_damage += 1
            spawn_zombies(zombie_count)
            
        if player.ammo < 10 and len(ammos) == 0:
            spawn_ammo()
        
        if pygame.sprite.spritecollide(player,zombies,False):
            current_time = pygame.time.get_ticks()
            if current_time - last_damage >= damage_cooldown:
                player.health = player.health - zombie_damage
                last_damage = current_time
                
        if player.health < 1:
            running = False
            
        if pygame.sprite.spritecollide(player,ammos,True):
            player.ammo += 50
        
    
    round_font = pygame.font.Font("Germania.ttf" , 25)
    round_text = round_font.render("ROUND: " + str(round_count), True , (255,0,0))
    round_text_rect = round_text.get_rect()  ##turns text into a rectangle
        
    mapp = draw_background()
    player.update()
    bullets.update()
    zombies.update(player)
    pygame.sprite.groupcollide(bullets,zombies,True,True)
    screen.blit(mapp,(0,0))
    bullets.draw(screen)
    player.draw(screen)
    zombies.draw(screen)
    ammos.draw(screen)
    player.draw_health(screen)
    player.draw_ammo(screen)
    round_text_rect.center = (550,615) 
    screen.blit(round_text,(round_text_rect))
        
    pygame.display.flip()
    clock.tick(60)
    
    
endfont = pygame.font.Font("Germania.ttf" , 70)
endtext = endfont.render("GAME OVER!" , True , (0,0,0))
endtext_rect = endtext.get_rect()  ##turns text into a rectangle
endtext_rect.center = (320,100) #

endsubfont = pygame.font.Font("Germania.ttf" , 40)
endsubtext = endsubfont.render("YOU MADE IT " + str(round_count) + " ROUNDS" , True , (0,0,0))
endsubtext_rect = endsubtext.get_rect()  ##turns text into a rectangle
endsubtext_rect.center = (320,180) #

endquitfont = pygame.font.Font("Germania.ttf" , 40)
endquittext = endquitfont.render("Press SPACE to exit" , True , (0,0,0))
endquittext_rect = endquittext.get_rect()  ##turns text into a rectangle
endquittext_rect.center = (320,260) #

#GAME INTRO - just use multiple loops, once on ends you continue to the next
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit_game() ## leave the whole window
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            quit_game()
        
        
    screen.fill((52,145,79))
                   #we put, top left corner of it goes at these cords
    screen.blit(endtext,(endtext_rect))
    screen.blit(endsubtext,(endsubtext_rect))
    screen.blit(endquittext,(endquittext_rect))
    pygame.display.flip()
    
    
    
    
    
    
    
    



