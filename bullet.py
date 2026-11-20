import pygame
import math

class Bullet(pygame.sprite.Sprite):
    def __init__(self,position,vx,vy):
        super().__init__()
        
        self.orig_image = pygame.image.load("bullet.png")
        self.orig_image.set_colorkey((0,255,0)) # skip over all pixels this color, gives transparency
        self.image = self.orig_image
        self.rect = self.image.get_rect(center=position)
        self.vx = vx
        self.vy = vy
        self.x = self.rect.centerx
        self.y = self.rect.centery #ideal player position
    
    
    
    def draw(self,screen):
        surface.blit(self.image,self.rect)
        
    
    def update(self):
        #move the player
        self.vy += .1 #gravity
        self.x += self.vx
        self.y += self.vy # update the ideal poston of the player 
        self.rect.center = (int(self.x), int(self.y)) # move the actual player
        
        if self.rect.right < 0 or self.rect.left > 640 or self.rect.bottom < 0 or self.rect.top > 592:
            self.kill()
        
