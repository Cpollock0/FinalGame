import math
import pygame


class Zombie(pygame.sprite.Sprite):
    def __init__(self,position, speed):
        super().__init__()
        
        self.orig_image = pygame.image.load("zombie.png")
        self.orig_image.set_colorkey((0,255,0)) # skip over all pixels this color, gives transparency
        self.image = self.orig_image
        self.rect = self.image.get_rect(center=position)
        self.vx = 0
        self.vy = 0
        self.speed = speed 
        self.x = self.rect.centerx
        self.y = self.rect.centery #ideal player position
        
        
    def draw(self,screen):
        screen.blit(self.image,self.rect)
            
            
    def update(self,player):
        #move the zombue toward the player
        zombie_x = self.rect.centerx
        zombie_y = self.rect.centery
        
        player_x = player.rect.centerx
        player_y = player.rect.centery
        
        delta_x = player_x - zombie_x
        delta_y = player_y - zombie_y
        
        rad_angle = math.atan2(delta_y,delta_x)
        
        self.vx = self.speed * math.cos(rad_angle)
        self.vy = self.speed * math.sin(rad_angle)
        
        self.x += self.vx
        self.y += self.vy
        self.rect.center = (int(self.x),int(self.y))
        
        
    