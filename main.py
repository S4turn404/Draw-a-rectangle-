import pygame
pygame.init()

window = pygame.display.set_mode((400,400))
pygame.display.set_caption("Rectangle")

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    window.fill((255,0,0))
    pygame.draw.rect(window, (0, 125, 255), pygame.Rect(100,150,90,60))
    pygame.display.flip()
pygame.quit()
