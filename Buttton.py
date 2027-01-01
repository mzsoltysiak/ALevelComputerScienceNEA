import pygame

#Button class
class Button():
    def __init__(self, x, y, image=None, scale=1, text=None,font=None, text_colour=(255,255,255)):
        self.text = text
        self.font = font
        self.text_colour = text_colour
        # Cgeck if an image is provided for the button
        if image != None:
            width = image.get_width()
            height = image.get_height()
            self.image = pygame.transform.smoothscale(image, (int(width * scale), int(height * scale)))
        # If Image is not provided, create a default button with text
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

# Selectable button class
class SelectableButton(Button):
    def __init__(self, x, y, image=None, scale=1, text=None,font=None, text_colour=(255,255,255), outline_width=12, outline_height=12, outline_x=0):

        # Inherit from Button class
        super().__init__(x, y, image, scale, text, font, text_colour)
        self.selected = False
        self.outline_width = outline_width
        self.outline_height = outline_height
        self.outline_x = outline_x

    def draw_button(self, surface):
        # Draw the button using the parent class method
        action  = super().draw_button(surface)

        if self.selected:
            box = self.rect.inflate(self.outline_width, self.outline_height)
            box.x += self.outline_x
            pygame.draw.rect(surface, (144, 238, 144), box, 5)

        return action

# Button Group class
class ButtonGroup:
    def __init__(self, buttons):
        self.buttons = buttons
        self.selected_button = None

        for button in self.buttons:
            if button.selected:
                self.selected_button = button
                break

    def draw_buttons(self, surface):
        # Draw all buttons in the group and handle selection
        for button in self.buttons:
            if button.draw_button(surface):

                if self.selected_button is not None:
                    self.selected_button.selected = False

                button.selected = True
                self.selected_button = button

    def get_selected_button(self):
        if self.selected_button != None:
            return self.selected_button.text

        return None