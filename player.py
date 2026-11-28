import math
import pygame

PLAYER_SPEED = 2


class Player(pygame.sprite.Sprite):
    def __init__(self,position):
        super().__init__()
        
        self.orig_image = pygame.image.load("player.png")
        self.orig_image.set_colorkey((0,255,0)) # skip over all pixels this color, gives transparency
        self.image = self.orig_image
        self.rect = self.image.get_rect(center=position)
        self.x = self.rect.centerx
        self.y = self.rect.centery #ideal player position
        self.vx = 0
        self.vy = 0
        self.health = 100
        self.max_health = 100
        self.ammo = 30
        
        
    def handle_event(self,event):
        if event.type == pygame.MOUSEMOTION:
            degrees = self.get_angle(event.pos)
            rad_angle = math.radians(degrees)
            self.image = pygame.transform.rotate(self.orig_image, degrees)#rortate fish to point to the cursor
        
        if event.type == pygame.KEYUP:
            if event.key==pygame.K_d:
                self.vx = 0
            if event.key==pygame.K_a:
                self.vx = 0
            if event.key==pygame.K_s:
                self.vy = 0
            if event.key==pygame.K_w:
                self.vy = 0
            
        if event.type == pygame.KEYDOWN:
            if event.key==pygame.K_d:
                self.vx = PLAYER_SPEED
            if event.key==pygame.K_a:
                self.vx = -PLAYER_SPEED
            if event.key==pygame.K_s:
                self.vy = PLAYER_SPEED
            if event.key==pygame.K_w:
                self.vy = -PLAYER_SPEED
            
        
        
        
    
    def update(self):
        self.rect.x += self.vx
        self.rect.y += self.vy
        if self.rect.x < 0:
            self.rect.x = 0
            self.vx = 0 
            
        if self.rect.x > 560:
            self.rect.x = 560
            self.vx = 0
            
        if self.rect.y > 512:
            self.rect.y = 512
            self.vy = 0
            
        if self.rect.y < 0:
            self.rect.y = 0
            self.vy = 0 
            

            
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
    
    def draw_health(self,screen):
        bar_width = 240
        bar_height = 30
        x = 20
        y = 600
        health_percentage = self.health / self.max_health
        pygame.draw.rect(screen, (255,0,0), (x,y,bar_width,bar_height))
        pygame.draw.rect(screen,(0,255,0),(x,y,bar_width * health_percentage, bar_height))
        pygame.draw.rect(screen,(0,0,0),(x,y,bar_width,bar_height), 2)
    
    def draw_ammo(self,screen):
        ammo_font = pygame.font.Font("Germania.ttf" , 25)
        ammo_text = ammo_font.render("AMMO: " + str(self.ammo), True , (255,0,0))
        ammo_text_rect = ammo_text.get_rect()  ##turns text into a rectangle
        ammo_text_rect.center = (400,615) #
        screen.blit(ammo_text,(ammo_text_rect))
        
    
