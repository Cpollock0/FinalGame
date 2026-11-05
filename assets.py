import math
import pygame


class Player(pygame.sprite.Sprite):
    def __init__(self,position):
        super().__init__()
        
        self.orig_image = pygame.image.load("player.png")
        self.orig_image.set_colorkey((0,255,0)) # skip over all pixels this color, gives transparency
        self.image = self.orig_image
        self.rect = self.image.get_rect(center=position)
        self.x = self.rect.centerx
        self.y = self.rect.centery #ideal player position
        
        
    def handle_event(self,event):
        if event.type == pygame.MOUSEMOTION:
            degrees = self.get_angle(event.pos)
            rad_angle = math.radians(degrees)
            self.image = pygame.transform.rotate(self.orig_image, degrees)#rortate fish to point to the cursor

            
    def get_angle(self,mouse_position):
        #determine angle between player and cursor
        player_x = self.rect.centerx # gives us center of player x value 
        player_y = self.rect.centery # gives us center of player x value
        cursor_x = mouse_position[0]
        cursor_y = mouse_position[1]            
        delta_y = player_y - cursor_y
        delta_x = cursor_x - player_x
            
        rad_angle = math.atan2(delta_y,delta_x)  # this works for 360 degrees, fixes issues with arctan, gives us -pi to pi
        
        degrees = math.degrees(rad_angle) # converts to degrees
        return degrees
    
    def draw(self,surface):
        surface.blit(self.image,self.rect)
        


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
        
