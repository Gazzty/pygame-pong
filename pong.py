import pygame

pygame.init()

screen = pygame.display.set_mode((1920, 1080))
clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit

    screen.fill("black")

    # Player 1
    player_rect = pygame.Rect(screen.get_width() / 2, 100, 200, 50)
    pygame.draw.rect(screen, (255, 255, 255), player_rect)

    pygame.display.flip()
    clock.tick(60)
