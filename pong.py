import pygame

pygame.init()

screen = pygame.display.set_mode((1920, 1080))
clock = pygame.time.Clock()

black_color = (255, 255, 255)

player_height = 40
player_width = 175
mov_speed = 35

ball_diameter = 15
ball_direction = 'R'
ball_speed_y = 10
ball_speed_x = 5
ball_direction_y = 'D'
ball_direction_x = ''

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
ball_rect = pygame.draw.circle(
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
            # Player movement
            if event.key == pygame.K_LEFT and player1_rect.x > 0:
                player1_rect.x -= mov_speed
            elif event.key == pygame.K_RIGHT and player1_rect.x + player_width < screen.get_width():
                player1_rect.x += mov_speed

    # PC movement
    if ball_rect.x > player2_rect.x:
        player2_rect.x += mov_speed
    elif ball_rect.x < player2_rect.x:
            player2_rect.x -= mov_speed

    # Ball movement (UP DOWN)
    if ball_direction_y == 'D':
        if (ball_rect.x >= player1_rect.x
            and ball_rect.x <= player1_rect.x + player_width
            and ball_rect.y >= player1_rect.y - player_height):
            ball_direction_y = 'U'

            if (ball_rect.x >= player1_rect.x
                    and ball_rect.x <= (player1_rect.x + player_width / 3)):
                ball_direction_x = 'L'
            elif ((ball_rect.x >= player1_rect.x + player_width / 3 * 2)
                  and (ball_rect.x <= player1_rect.x + player_width)):
                ball_direction_x = 'R'
            else:
                ball_direction_x = ''

    elif ball_direction_y == 'U':
        if (ball_rect.x >= player2_rect.x
            and ball_rect.x <= player2_rect.x + player_width
            and ball_rect.y <= player2_rect.y + player_height):
            ball_direction_y = 'D'
        
    
    if ball_direction_y == 'U':
        ball_rect.y -= ball_speed_y
    elif ball_direction_y == 'D':
        ball_rect.y += ball_speed_y
    
    if ball_direction_x == 'R':
        ball_rect.x += ball_speed_x
    elif ball_direction_x == 'L':
        ball_rect.x -= ball_speed_x
    else:
        ball_rect.x = ball_rect.x


    # Redraw players and screen
    screen.fill("black")
    pygame.draw.rect(screen, black_color, player1_rect)
    pygame.draw.rect(screen, black_color, player2_rect)
    ball_rect = pygame.draw.circle(
        screen,
        (255,  255, 255),
        (ball_rect.x + ball_diameter, ball_rect.y + ball_diameter),
        ball_diameter
    )
    pygame.display.flip()
    clock.tick(30)
