import pygame

pygame.init()

screen = pygame.display.set_mode((1920, 1080))
clock = pygame.time.Clock()

player_height = 40
player_width = 175
ball_diameter = 15

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit

    screen.fill("black")

    # Player 1
    player1_rect = pygame.Rect(
        screen.get_width() / 2 - player_width / 2,
        screen.get_height() - player_height - 100,
        player_width,
        player_height
    )
    pygame.draw.rect(screen, (255, 255, 255), player1_rect)
    # Player 2
    player2_rect = pygame.Rect(
        screen.get_width() / 2 - player_width / 2,
        100 - player_height,
        player_width,
        player_height
    )
    pygame.draw.rect(screen, (255, 255, 255), player2_rect)

    # Ball
    pygame.draw.circle(
        screen,
        (255,  255, 255),
        (screen.get_width() / 2 - ball_diameter / 2, screen.get_height() / 2 - ball_diameter / 2),
        ball_diameter
    )

    pygame.display.flip()
    clock.tick(60)
