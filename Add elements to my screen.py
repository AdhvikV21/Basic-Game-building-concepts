import pygame

pygame.init()
screen = pygame.display.set_mode((640, 480))
pygame.display.set_caption("My first game screen")

font = pygame.font.Font(None, 74)
text_surface = font.render("My first game screen", True, (0, 0, 0))
text_rect = text_surface.get_rect(center=(320, 120))

center_rect = pygame.Rect(0, 0, 200, 100)
center_rect.center = (320, 240)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((255, 255, 255))
    pygame.draw.rect(screen, (255, 0, 0), center_rect)
    screen.blit(text_surface, text_rect)
    
    pygame.display.flip()

pygame.quit()