# Importing Libraries
import pygame
# Importing Button class from Buttton 
from Buttton import Button, SelectableButton, ButtonGroup


# Initialising Pygame Library
pygame.init()

# Defining Colours
BLACK = (0,0,0)
WHITE = (255,255,255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
CYAN = (0, 255, 255)
MAGENTA = (255, 0, 255)
GOLD = (212, 175, 55)
IVORY = (255, 255, 240)

# Board theme colours
Classic = ((240, 217, 181), (181, 136, 99))
Wood = ((222, 184, 135), (139, 90, 43))
Green = ((235, 236, 208), (119, 149, 86))
Blue = ((222, 227, 240), (80, 110, 150))
Dark = ((170, 170, 170), (65, 65, 65))



# Setting up screen variables
WIDTH = 1000
HEIGHT = 600
screensize = [WIDTH,HEIGHT]
screen = pygame.display.set_mode(screensize)

# Declaring the locations
talina = "Assets/Talina.otf"
background = pygame.image.load("Assets/difficultybackground.png").convert_alpha()
timer_up = pygame.image.load("Assets/timerup.png").convert_alpha()
timer_down = pygame.image.load("Assets/timerdown.png").convert_alpha()
play_button = pygame.image.load("Assets/startbutton.png").convert_alpha()

# Declaring Piece Locations Cx C = Classic x = Piece notation

# White Pieces   
CK = pygame.image.load("Assets/pieces/classic/wK.png").convert_alpha()
CQ = pygame.image.load("Assets/pieces/classic/wQ.png").convert_alpha()
CR = pygame.image.load("Assets/pieces/classic/wR.png").convert_alpha()
CB = pygame.image.load("Assets/pieces/classic/wB.png").convert_alpha()
CN = pygame.image.load("Assets/pieces/classic/wN.png").convert_alpha()
CP = pygame.image.load("Assets/pieces/classic/wP.png").convert_alpha()

# Black Pieces
BCK = pygame.image.load("Assets/pieces/classic/bK.png").convert_alpha()
BCQ = pygame.image.load("Assets/pieces/classic/bQ.png").convert_alpha()
BCR = pygame.image.load("Assets/pieces/classic/bR.png").convert_alpha()
BCB = pygame.image.load("Assets/pieces/classic/bB.png").convert_alpha()
BCN = pygame.image.load("Assets/pieces/classic/bN.png").convert_alpha()
BCP = pygame.image.load("Assets/pieces/classic/bP.png").convert_alpha()



# Declaring Piece Locations Tx T = Totoy x = Piece notation

# White Pieces
TK = pygame.image.load("Assets/pieces/totoy/wK.png").convert_alpha()
TQ = pygame.image.load("Assets/pieces/totoy/wQ.png").convert_alpha()
TR = pygame.image.load("Assets/pieces/totoy/wR.png").convert_alpha()
TB = pygame.image.load("Assets/pieces/totoy/wB.png").convert_alpha()
TN = pygame.image.load("Assets/pieces/totoy/wN.png").convert_alpha()
TP = pygame.image.load("Assets/pieces/totoy/wP.png").convert_alpha()

# Black Pieces
BTK = pygame.image.load("Assets/pieces/totoy/bK.png").convert_alpha()
BTQ = pygame.image.load("Assets/pieces/totoy/bQ.png").convert_alpha()
BTR = pygame.image.load("Assets/pieces/totoy/bR.png").convert_alpha()
BTB = pygame.image.load("Assets/pieces/totoy/bB.png").convert_alpha()
BTN = pygame.image.load("Assets/pieces/totoy/bN.png").convert_alpha()
BTP = pygame.image.load("Assets/pieces/totoy/bP.png").convert_alpha()

# Declaring Piece Locations Wx W = Wooden x = Piece notation

# White Pieces
WK = pygame.image.load("Assets/pieces/wooden/wK.png").convert_alpha()
WQ = pygame.image.load("Assets/pieces/wooden/wQ.png").convert_alpha()
WR = pygame.image.load("Assets/pieces/wooden/wR.png").convert_alpha()
WB = pygame.image.load("Assets/pieces/wooden/wB.png").convert_alpha()
WN = pygame.image.load("Assets/pieces/wooden/wN.png").convert_alpha()
WP = pygame.image.load("Assets/pieces/wooden/wP.png").convert_alpha()

# Black Pieces
BWK = pygame.image.load("Assets/pieces/wooden/bK.png").convert_alpha()
BWQ = pygame.image.load("Assets/pieces/wooden/bQ.png").convert_alpha()
BWR = pygame.image.load("Assets/pieces/wooden/bR.png").convert_alpha()
BWB = pygame.image.load("Assets/pieces/wooden/bB.png").convert_alpha()
BWN = pygame.image.load("Assets/pieces/wooden/bN.png").convert_alpha()
BWP = pygame.image.load("Assets/pieces/wooden/bP.png").convert_alpha()

# Declaring Piece Locations Mx M = Merida x = Piece notation

# White Pieces
MK = pygame.image.load("Assets/pieces/merida/wK.png").convert_alpha()
MQ = pygame.image.load("Assets/pieces/merida/wQ.png").convert_alpha()
MR = pygame.image.load("Assets/pieces/merida/wR.png").convert_alpha()
MB = pygame.image.load("Assets/pieces/merida/wB.png").convert_alpha()
MN = pygame.image.load("Assets/pieces/merida/wN.png").convert_alpha()
MP = pygame.image.load("Assets/pieces/merida/wP.png").convert_alpha()

# Black Pieces
BMK = pygame.image.load("Assets/pieces/merida/bK.png").convert_alpha()
BMQ = pygame.image.load("Assets/pieces/merida/bQ.png").convert_alpha()
BMR = pygame.image.load("Assets/pieces/merida/bR.png").convert_alpha()
BMB = pygame.image.load("Assets/pieces/merida/bB.png").convert_alpha()
BMN = pygame.image.load("Assets/pieces/merida/bN.png").convert_alpha()
BMP = pygame.image.load("Assets/pieces/merida/bP.png").convert_alpha()

# Declaring Piece Locations Fx F = Fantasy x = Piece notation

# White Pieces
FK = pygame.image.load("Assets/pieces/fantasy/wK.png").convert_alpha()
FQ = pygame.image.load("Assets/pieces/fantasy/wQ.png").convert_alpha()
FR = pygame.image.load("Assets/pieces/fantasy/wR.png").convert_alpha()
FB = pygame.image.load("Assets/pieces/fantasy/wB.png").convert_alpha()
FN = pygame.image.load("Assets/pieces/fantasy/wN.png").convert_alpha()
FP = pygame.image.load("Assets/pieces/fantasy/wP.png").convert_alpha()

# Black Pieces
BFK = pygame.image.load("Assets/pieces/fantasy/bK.png").convert_alpha()
BFQ = pygame.image.load("Assets/pieces/fantasy/bQ.png").convert_alpha()
BFR = pygame.image.load("Assets/pieces/fantasy/bR.png").convert_alpha()
BFB = pygame.image.load("Assets/pieces/fantasy/bB.png").convert_alpha()
BFN = pygame.image.load("Assets/pieces/fantasy/bN.png").convert_alpha()
BFP = pygame.image.load("Assets/pieces/fantasy/bP.png").convert_alpha()

# Declaring the Piece Locations Kx K = Kreamandcopper x = Piece notation

# White Pieces
KK = pygame.image.load("Assets/pieces/kreamandcopper/wK.png").convert_alpha()
KQ = pygame.image.load("Assets/pieces/kreamandcopper/wQ.png").convert_alpha()
KR = pygame.image.load("Assets/pieces/kreamandcopper/wR.png").convert_alpha()
KB = pygame.image.load("Assets/pieces/kreamandcopper/wB.png").convert_alpha()
KN = pygame.image.load("Assets/pieces/kreamandcopper/wN.png").convert_alpha()
KP = pygame.image.load("Assets/pieces/kreamandcopper/wP.png").convert_alpha()

# Black Pieces
BKK = pygame.image.load("Assets/pieces/kreamandcopper/bK.png").convert_alpha()
BKQ = pygame.image.load("Assets/pieces/kreamandcopper/bQ.png").convert_alpha()
BKR = pygame.image.load("Assets/pieces/kreamandcopper/bR.png").convert_alpha()
BKB = pygame.image.load("Assets/pieces/kreamandcopper/bB.png").convert_alpha()
BKN = pygame.image.load("Assets/pieces/kreamandcopper/bN.png").convert_alpha()
BKP = pygame.image.load("Assets/pieces/kreamandcopper/bP.png").convert_alpha()

# Using smoothscale to resize the images to 60x60 pixels

# White pieces
CK = pygame.transform.smoothscale(CK, (60, 60))
CQ = pygame.transform.smoothscale(CQ, (60, 60))
CR = pygame.transform.smoothscale(CR, (60, 60))
CB = pygame.transform.smoothscale(CB, (60, 60))
CN = pygame.transform.smoothscale(CN, (60, 60))
CP = pygame.transform.smoothscale(CP, (60, 60))

# Black pieces 
BCK = pygame.transform.smoothscale(BCK, (60, 60))
BCQ = pygame.transform.smoothscale(BCQ, (60, 60))
BCR = pygame.transform.smoothscale(BCR, (60, 60))
BCB = pygame.transform.smoothscale(BCB, (60, 60))
BCN = pygame.transform.smoothscale(BCN, (60, 60))
BCP = pygame.transform.smoothscale(BCP, (60, 60))

# Using smoothscale to resize the images to 60x60 pixels

# White pieces
TK = pygame.transform.smoothscale(TK, (60, 60))
TQ = pygame.transform.smoothscale(TQ, (60, 60))
TR = pygame.transform.smoothscale(TR, (60, 60))
TB = pygame.transform.smoothscale(TB, (60, 60))
TN = pygame.transform.smoothscale(TN, (60, 60))
TP = pygame.transform.smoothscale(TP, (60, 60))

# Black pieces
BTK = pygame.transform.smoothscale(BTK, (60, 60))
BTQ = pygame.transform.smoothscale(BTQ, (60, 60))
BTR = pygame.transform.smoothscale(BTR, (60, 60))
BTB = pygame.transform.smoothscale(BTB, (60, 60))
BTN = pygame.transform.smoothscale(BTN, (60, 60))
BTP = pygame.transform.smoothscale(BTP, (60, 60))

# Using smoothscale to resize the images to 60x60 pixels

# White pieces
WK = pygame.transform.smoothscale(WK, (60, 60))
WQ = pygame.transform.smoothscale(WQ, (60, 60))
WR = pygame.transform.smoothscale(WR, (60, 60))
WB = pygame.transform.smoothscale(WB, (60, 60))
WN = pygame.transform.smoothscale(WN, (60, 60))
WP = pygame.transform.smoothscale(WP, (60, 60))

# Black pieces
BWK = pygame.transform.smoothscale(BWK, (60, 60))
BWQ = pygame.transform.smoothscale(BWQ, (60, 60))
BWR = pygame.transform.smoothscale(BWR, (60, 60))
BWB = pygame.transform.smoothscale(BWB, (60, 60))
BWN = pygame.transform.smoothscale(BWN, (60, 60))
BWP = pygame.transform.smoothscale(BWP, (60, 60))

# Using smoothscale to resize the images to 60x60 pixels

# White pieces
MK = pygame.transform.smoothscale(MK, (60, 60))
MQ = pygame.transform.smoothscale(MQ, (60, 60))
MR = pygame.transform.smoothscale(MR, (60, 60))
MB = pygame.transform.smoothscale(MB, (60, 60))
MN = pygame.transform.smoothscale(MN, (60, 60))
MP = pygame.transform.smoothscale(MP, (60, 60))

# Black pieces
BMK = pygame.transform.smoothscale(BMK, (60, 60))
BMQ = pygame.transform.smoothscale(BMQ, (60, 60))
BMR = pygame.transform.smoothscale(BMR, (60, 60))
BMB = pygame.transform.smoothscale(BMB, (60, 60))
BMN = pygame.transform.smoothscale(BMN, (60, 60))
BMP = pygame.transform.smoothscale(BMP, (60, 60))

# Using smoothscale to resize the images to 60x60 pixels

# White pieces
FK = pygame.transform.smoothscale(FK, (60, 60))
FQ = pygame.transform.smoothscale(FQ, (60, 60))
FR = pygame.transform.smoothscale(FR, (60, 60))
FB = pygame.transform.smoothscale(FB, (60, 60))
FN = pygame.transform.smoothscale(FN, (60, 60))
FP = pygame.transform.smoothscale(FP, (60, 60))

# Black pieces
BFK = pygame.transform.smoothscale(BFK, (60, 60))
BFQ = pygame.transform.smoothscale(BFQ, (60, 60))
BFR = pygame.transform.smoothscale(BFR, (60, 60))
BFB = pygame.transform.smoothscale(BFB, (60, 60))
BFN = pygame.transform.smoothscale(BFN, (60, 60))
BFP = pygame.transform.smoothscale(BFP, (60, 60))

# Using smoothscale to resize the images to 60x60 pixels

# White pieces
KK = pygame.transform.smoothscale(KK, (60, 60))
KQ = pygame.transform.smoothscale(KQ, (60, 60))
KR = pygame.transform.smoothscale(KR, (60, 60))
KB = pygame.transform.smoothscale(KB, (60, 60))
KN = pygame.transform.smoothscale(KN, (60, 60))
KP = pygame.transform.smoothscale(KP, (60, 60))

# black pieces
BKK = pygame.transform.smoothscale(BKK, (60, 60))
BKQ = pygame.transform.smoothscale(BKQ, (60, 60))
BKR = pygame.transform.smoothscale(BKR, (60, 60))
BKB = pygame.transform.smoothscale(BKB, (60, 60))
BKN = pygame.transform.smoothscale(BKN, (60, 60))
BKP = pygame.transform.smoothscale(BKP, (60, 60))

# Smoothscale the timer images to 50x50 pixels
timer_up = pygame.transform.smoothscale(timer_up, (50, 50))
timer_down = pygame.transform.smoothscale(timer_down, (50, 50))

# Creating a classic white surface
classic_surface = pygame.Surface((500, 120), pygame.SRCALPHA)
classic_surface.blit(CK, (160, 10))
classic_surface.blit(CQ, (210, 10))
classic_surface.blit(CR, (260, 10))
classic_surface.blit(CB, (310, 10))
classic_surface.blit(CN, (360, 10))
classic_surface.blit(CP, (410, 10))

# Creating a classic black surface
classic_black_surface = pygame.Surface((500, 120), pygame.SRCALPHA)
classic_black_surface.blit(BCK, (160, 10))
classic_black_surface.blit(BCQ, (210, 10))
classic_black_surface.blit(BCR, (260, 10))
classic_black_surface.blit(BCB, (310, 10))
classic_black_surface.blit(BCN, (360, 10))
classic_black_surface.blit(BCP, (410, 10))

# Creating a white totoy surface
totoy_surface = pygame.Surface((500, 120), pygame.SRCALPHA)
totoy_surface.blit(TK, (160, 10))
totoy_surface.blit(TQ, (210, 10))
totoy_surface.blit(TR, (260, 10))
totoy_surface.blit(TB, (310, 10))
totoy_surface.blit(TN, (360, 10))
totoy_surface.blit(TP, (410, 10))

# Creating a totoy black surface
totoy_black_surface = pygame.Surface((500, 120), pygame.SRCALPHA)
totoy_black_surface.blit(BTK, (160, 10))
totoy_black_surface.blit(BTQ, (210, 10))
totoy_black_surface.blit(BTR, (260, 10))
totoy_black_surface.blit(BTB, (310, 10))
totoy_black_surface.blit(BTN, (360, 10))
totoy_black_surface.blit(BTP, (410, 10))


# Creating a white wooden surface
wooden_surface = pygame.Surface((500, 120), pygame.SRCALPHA)
wooden_surface.blit(WK, (160, 10))
wooden_surface.blit(WQ, (210, 10))
wooden_surface.blit(WR, (260, 10))
wooden_surface.blit(WB, (310, 10))
wooden_surface.blit(WN, (360, 10))
wooden_surface.blit(WP, (410, 10))

# Creating a black wooden surface
wooden_black_surface = pygame.Surface((500, 120), pygame.SRCALPHA)
wooden_black_surface.blit(BWK, (160, 10))
wooden_black_surface.blit(BWQ, (210, 10))
wooden_black_surface.blit(BWR, (260, 10))
wooden_black_surface.blit(BWB, (310, 10))
wooden_black_surface.blit(BWN, (360, 10))
wooden_black_surface.blit(BWP, (410, 10))

# Creating a white merida surface
merida_surface = pygame.Surface((500, 120), pygame.SRCALPHA)
merida_surface.blit(MK, (160, 10))
merida_surface.blit(MQ, (210, 10))
merida_surface.blit(MR, (260, 10))
merida_surface.blit(MB, (310, 10))
merida_surface.blit(MN, (360, 10))
merida_surface.blit(MP, (410, 10))

# Creating a black merida surface
merida_black_surface = pygame.Surface((500, 120), pygame.SRCALPHA)
merida_black_surface.blit(BMK, (160, 10))
merida_black_surface.blit(BMQ, (210, 10))
merida_black_surface.blit(BMR, (260, 10))
merida_black_surface.blit(BMB, (310, 10))
merida_black_surface.blit(BMN, (360, 10))
merida_black_surface.blit(BMP, (410, 10))

# creating a white fantasy surface
fantasy_surface = pygame.Surface((500, 120), pygame.SRCALPHA)
fantasy_surface.blit(FK, (160, 10))
fantasy_surface.blit(FQ, (210, 10))
fantasy_surface.blit(FR, (260, 10))
fantasy_surface.blit(FB, (310, 10))
fantasy_surface.blit(FN, (360, 10))
fantasy_surface.blit(FP, (410, 10))

# creating a black fantasy surface
fantasy_black_surface = pygame.Surface((500, 120), pygame.SRCALPHA)
fantasy_black_surface.blit(BFK, (160, 10))
fantasy_black_surface.blit(BFQ, (210, 10))
fantasy_black_surface.blit(BFR, (260, 10))
fantasy_black_surface.blit(BFB, (310, 10))
fantasy_black_surface.blit(BFN, (360, 10))
fantasy_black_surface.blit(BFP, (410, 10))

# creating a white kreamandcopper surface
kreamandcopper_surface = pygame.Surface((500, 120), pygame.SRCALPHA)
kreamandcopper_surface.blit(KK, (160, 10))
kreamandcopper_surface.blit(KQ, (210, 10))
kreamandcopper_surface.blit(KR, (260, 10))
kreamandcopper_surface.blit(KB, (310, 10))
kreamandcopper_surface.blit(KN, (360, 10))
kreamandcopper_surface.blit(KP, (410, 10))

# creating a black kreamandcopper surface
kreamandcopper_black_surface = pygame.Surface((500, 120), pygame.SRCALPHA)
kreamandcopper_black_surface.blit(BKK, (160, 10))
kreamandcopper_black_surface.blit(BKQ, (210, 10))
kreamandcopper_black_surface.blit(BKR, (260, 10))
kreamandcopper_black_surface.blit(BKB, (310, 10))
kreamandcopper_black_surface.blit(BKN, (360, 10))
kreamandcopper_black_surface.blit(BKP, (410, 10))


#Font file names
title = pygame.font.Font(talina, 25)
button_font = pygame.font.Font(talina, 25)
classic_font = pygame.font.Font(talina, 25)
totoy_font = pygame.font.Font(talina, 25)
wooden_font = pygame.font.Font(talina, 25)
merida_font = pygame.font.Font(talina, 25)
fantasy_font = pygame.font.Font(talina, 25)
kreamandcopper_font = pygame.font.Font(talina, 25)
timer_font = pygame.font.Font(None, 35)

# Blitting the text onto the surfaces
classic_text = classic_font.render("Classic Pieces", True, IVORY)
classic_surface.blit(classic_text, (175, 70))
black_classic_text = classic_font.render("Classic Pieces", True, IVORY)
classic_black_surface.blit(black_classic_text, (175, 70))

totoy_text = totoy_font.render("Totoy Pieces", True, IVORY)
totoy_surface.blit(totoy_text, (175, 70))
black_totoy_text = totoy_font.render("Totoy Pieces", True, IVORY)
totoy_black_surface.blit(black_totoy_text, (175, 70))

wooden_text = wooden_font.render("Wooden Pieces", True, IVORY)
wooden_surface.blit(wooden_text, (175, 70))
black_wooden_text = wooden_font.render("Wooden Pieces", True, IVORY)
wooden_black_surface.blit(black_wooden_text, (175, 70))

merida_text = merida_font.render("Merida Pieces", True, IVORY)
merida_surface.blit(merida_text, (175, 70))
black_merida_text = merida_font.render("Merida Pieces", True, IVORY)
merida_black_surface.blit(black_merida_text, (175, 70))

fantasy_text = fantasy_font.render("Fantasy Pieces", True, IVORY)
fantasy_surface.blit(fantasy_text, (175, 70))
black_fantasy_text = fantasy_font.render("Fantasy Pieces", True, IVORY)
fantasy_black_surface.blit(black_fantasy_text, (175, 70))

kreamandcopper_text = kreamandcopper_font.render("Cream and Copper", True, IVORY)
kreamandcopper_surface.blit(kreamandcopper_text, (175, 70))
black_kreamandcopper_text = kreamandcopper_font.render("Cream and Copper", True, IVORY)
kreamandcopper_black_surface.blit(black_kreamandcopper_text, (175, 70))

# Setting the window caption
pygame.display.set_caption("Difficulty Selection Screen")

# Clock setup
clock = pygame.time.Clock()


# Buttons
easy = SelectableButton(50, 100, text="Easy", font=button_font, text_colour=IVORY)
medium = SelectableButton(50, 150, text="Medium", font=button_font, text_colour=IVORY)
hard = SelectableButton(50, 200, text="Hard", font=button_font, text_colour=IVORY)
extreme = SelectableButton(50, 250, text="Extreme", font=button_font, text_colour=IVORY)

classic = SelectableButton(500, 0, image=classic_surface, outline_width=-200, outline_height=-20, outline_x=60)
totoy = SelectableButton(500, 100, image=totoy_surface, outline_width=-200, outline_height=-20, outline_x=60)
wooden = SelectableButton(500, 200, image=wooden_surface, outline_width=-200, outline_height=-20, outline_x=60)
merida = SelectableButton(500, 300, image=merida_surface, outline_width=-200, outline_height=-20, outline_x=60)
fantasy = SelectableButton(500, 400, image=fantasy_surface, outline_width=-200, outline_height=-20, outline_x=60)
kreamandcopper = SelectableButton(500, 500, image=kreamandcopper_surface, outline_width=-200, outline_height=-20, outline_x=60)

timer_up_button = Button(175, 500, image=timer_up, scale=1)
timer_down_button = Button(175, 550, image=timer_down, scale=1)

white = SelectableButton(300, 75, text="White", font=button_font, text_colour=IVORY)
black = SelectableButton(400, 75, text="Black", font=button_font, text_colour=IVORY)

classic_theme = SelectableButton(300, 150, text="Classic", font=button_font, text_colour=IVORY)
wooden_theme = SelectableButton(300, 200, text="Wooden", font=button_font, text_colour=IVORY)
green_theme = SelectableButton(300, 250, text="Green", font=button_font, text_colour=IVORY)
blue_theme = SelectableButton(300, 300, text="Blue", font=button_font, text_colour=IVORY)
dark_theme = SelectableButton(300, 350, text="Dark", font=button_font, text_colour=IVORY)

play_button = Button(425, 500, image=play_button, scale=0.125)

# Initial Variables 
white.selected = True
classic_theme.selected = True
timer_seconds = 0

# Creating a button group
difficulty_group = ButtonGroup([easy, medium, hard, extreme])
piece_group = ButtonGroup([classic, totoy, wooden, merida, fantasy, kreamandcopper])
colour_group = ButtonGroup([white, black])
theme_group = ButtonGroup([classic_theme, wooden_theme, green_theme, blue_theme, dark_theme])


def draw_chessboard(screen, x, y, square_size, light_color, dark_color):
    for row in range(8):
        for col in range(8):
            square_color = light_color if (row + col) % 2 == 0 else dark_color
            pygame.draw.rect(screen, square_color, (x + col * square_size, y + row * square_size, square_size, square_size))

# Program loop
done = False
while done == False:
    # All events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    
    # Draw onto the screen
    screen.fill(WHITE)

    # Setting up the font
    font = pygame.font.Font(None, 25)
    talina_font = pygame.font.Font(talina, 25)
    timer_font = pygame.font.SysFont(None, 95)
    
    # Blitting the start background
    screen.blit(background, (0, 0))
    
    # Creating the title
    text1 = title.render(("Difficulty Selection"),True, BLACK)
    
    # Blitting the title
    screen.blit(text1, [5, 25])

    # Blitting the buttons and checking if there pressed
    difficulty_group.draw_buttons(screen)
    piece_group.draw_buttons(screen)
    if white.selected:
        player_colour = "White"

    elif black.selected:
        player_colour = "Black"

    # Checking if the color buttons are pressed and if so set the surfaces are swapped to the corresponding color
    if player_colour == "White":
        classic.image = classic_surface
        totoy.image = totoy_surface
        wooden.image = wooden_surface
        merida.image = merida_surface
        fantasy.image = fantasy_surface
        kreamandcopper.image = kreamandcopper_surface

    elif player_colour == "Black":
        classic.image = classic_black_surface
        totoy.image = totoy_black_surface
        wooden.image = wooden_black_surface
        merida.image = merida_black_surface
        fantasy.image = fantasy_black_surface
        kreamandcopper.image = kreamandcopper_black_surface

    # Drawing piece style buttons
    colour_group.draw_buttons(screen)

    # Checking if the theme buttons are pressed and if so set the selected_theme variable to the corresponding theme
    theme_group.draw_buttons(screen)

    if classic_theme.selected:
        selected_theme = "Classic"

    elif wooden_theme.selected:
        selected_theme = "Wooden"

    elif green_theme.selected:
        selected_theme = "Green"

    elif blue_theme.selected:
        selected_theme = "Blue"

    elif dark_theme.selected:
        selected_theme = "Dark"
    
    if selected_theme == "Classic":
        light_colour = Classic[0]
        dark_colour = Classic[1]

    elif selected_theme == "Wooden":
        light_colour = Wood[0]
        dark_colour = Wood[1]

    elif selected_theme == "Green":
        light_colour = Green[0]
        dark_colour = Green[1]

    elif selected_theme == "Blue":
        light_colour = Blue[0]
        dark_colour = Blue[1]

    elif selected_theme == "Dark":
        light_colour = Dark[0]
        dark_colour = Dark[1]

    # Drawing the chessboard with the selected theme colors
    draw_chessboard(screen, 425, 175, 20, light_colour, dark_colour)

    # Blitting the timer buttons and checking if they are pressed and if so add 30 seconds to the timer or subtract 30 seconds from the timer
    if timer_up_button.draw_button(screen):
        timer_seconds += 30

    if timer_down_button.draw_button(screen):
        timer_seconds = max(0, timer_seconds - 30)

    #Timer variable to convert seconds into minutes and seconds
    minutes = timer_seconds // 60
    seconds = timer_seconds % 60

    # Creating the timer text and blitting it onto the screen
    test_text = timer_font.render(f"{minutes:02d}:{seconds:02d}", True, BLACK)
    screen.blit(test_text, (0, 520))  

    # Checking if all the buttons are pressed before moving onto next screen
    all_pressed=(
        any(button.selected for button in difficulty_group.buttons) and
        any(button.selected for button in piece_group.buttons) and
        any(button.selected for button in colour_group.buttons) and
        any(button.selected for button in theme_group.buttons)
    )

    if play_button.draw_button(screen):

        if all_pressed:

            selected_difficulty = difficulty_group.get_selected_button()

            selected_piece = (
                "Classic" if classic.selected else
                "Totoy" if totoy.selected else
                "Wooden" if wooden.selected else
                "Merida" if merida.selected else
                "Fantasy" if fantasy.selected else
                "Kreamandcopper")

            selected_colour = colour_group.get_selected_button()
            selected_theme = theme_group.get_selected_button()

            import GameScreen

            if timer_seconds == 0:
                timer_seconds = None  # Set to None if no timer is selected
            else:
                timer_seconds = timer_seconds  # Keep the selected timer value

            # Calling the main function from GameScreen.py and passing the selected variables to it
            GameScreen.main(
                selected_difficulty,
                selected_piece,
                selected_colour,
                selected_theme,
                timer_seconds)
            done = True

        else:
            print("Please make all your selections.")



    # Draws behind the screen and flips it over so the user sees
    pygame.display.flip()
    
    # Set the clock timer
    clock.tick(20)

# Close the tab
pygame.quit()
    
    
    
