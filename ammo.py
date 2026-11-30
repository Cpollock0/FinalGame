import pygame

class Ammo(pygame.sprite.Sprite):
    def __init__(self,position):
        super().__init__()
        
        self.orig_image = pygame.image.load("ammo.png")
        self.orig_image.set_colorkey((0,255,0)) # skip over all pixels this color, gives transparency
        self.image = self.orig_image
        self.rect = self.image.get_rect(center=position)
        
        
    def draw(self,screen):
        screen.blit(self.image,self.rect)
            
