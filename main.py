import pygame

pygame.init()

#Fenster

RESOLUTION =  WIDTH, HEIGHT =(1024,768)  # Breite, Hoehe in Pixel
screen = pygame.display.set_mode(RESOLUTION)   

# Player
player = pygame.Rect(462, 309, 50, 50)


# Game loop

while True: 

    # Event handler

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()

    # Rendern
    screen.fill((255, 255, 255))
    pygame.draw.rect(screen, (0, 255, 255), player)
    pygame.display.flip()
