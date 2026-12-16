import pygame

#Button class
class Button():
    def __init__(self, x, y, image=None, scale=1, text=None,font=None, text_colour=(255,255,255)):
        self.text = text
        self.font = font
        self.text_colour = text_colour
        
        if image != None:
            width = image.get_width()
            height = image.get_height()
            self.image = pygame.transform.scale(image, (int(width * scale), int(height * scale)))
        else:
            if self.font == None:
                self.font = pygame.font.SysFont("arialblack", 40)
            self.image = self.font.render(self.text, True, self.text_colour)
            
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.clicked = False

    def draw_button(self, surface):
        action = False
        pos = pygame.mouse.get_pos()
        
        if self.rect.collidepoint(pos):
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
                self.clicked = True
                action = True

            if pygame.mouse.get_pressed()[0] == 0:
                self.clicked = False
        surface.blit(self.image, (self.rect.x, self.rect.y))
        
        return action
