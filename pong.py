import pygame

pygame.init()

screen = pygame.display.set_mode((1920, 1080))
clock = pygame.time.Clock()

black_color = (255, 255, 255)

player_height = 40
player_width = 175
ball_diameter = 15

# Print initial position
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

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit

        if event.type == pygame.KEYDOWN:
            # Movement
            if event.key == pygame.K_LEFT and player1_rect.x > 0:
                player1_rect.x -= 50
            elif event.key == pygame.K_RIGHT and player1_rect.x + player_width < screen.get_width():
                player1_rect.x += 50


    # Redraw players and screen
    screen.fill("black")
    pygame.draw.rect(screen, black_color, player1_rect)
    pygame.draw.rect(screen, black_color, player2_rect)
    pygame.draw.circle(
        screen,
        (255,  255, 255),
        (screen.get_width() / 2 - ball_diameter / 2, screen.get_height() / 2 - ball_diameter / 2),
        ball_diameter
    )
    pygame.display.flip()
    clock.tick(60)
