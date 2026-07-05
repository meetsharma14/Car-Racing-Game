import pygame
import random

# Initialize pygame
pygame.init()

# Screen settings
WIDTH = 500
HEIGHT = 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Car Racing Game")

# Clock
clock = pygame.time.Clock()
FPS = 60

# Colors
WHITE = (255,255,255)
BLACK = (0,0,0)
GRAY = (50,50,50)
YELLOW = (255,255,0)
RED = (255,0,0)
GREEN = (0,180,0)
LIGHT_GREEN = (0,220,0)

# Fonts
font = pygame.font.SysFont("Arial",30)
small_font = pygame.font.SysFont("Arial",22)

# Load images
player_car = pygame.image.load("player.png")
enemy_car = pygame.image.load("enemy.png")

# Rotate and resize images
player_car = pygame.transform.rotate(player_car,-90)
enemy_car = pygame.transform.rotate(enemy_car,-90)

player_car = pygame.transform.scale(player_car,(60,110))
enemy_car = pygame.transform.scale(enemy_car,(60,110))

# Car settings
player_width = 60
player_height = 110

enemy_width = 60
enemy_height = 110

player_speed = 7

# Road animation
line_y = 0

# Game state
game_state = "menu"

# Start button
button_width = 200
button_height = 60

button_x = WIDTH//2 - button_width//2
button_y = 360

start_button = pygame.Rect(
    button_x,
    button_y,
    button_width,
    button_height
)

# Restart game function
def restart_game():

    global player_x
    global player_y
    global enemy_x
    global enemy_y
    global enemy_speed
    global score
    global game_state

    player_x = WIDTH//2-player_width//2
    player_y = HEIGHT-140

    enemy_x = random.randint(100, WIDTH-160)
    enemy_y = -120

    enemy_speed = 6
    score = 0

    game_state = "playing"


# Initial setup
player_x = WIDTH//2-player_width//2
player_y = HEIGHT-140

enemy_x = random.randint(100, WIDTH-160)
enemy_y = -120

enemy_speed = 6
score = 0

# Main loop
running = True

while running:

    clock.tick(FPS)

    # Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Mouse click
        if event.type == pygame.MOUSEBUTTONDOWN:

            if game_state == "menu":

                mouse_pos = pygame.mouse.get_pos()

                if start_button.collidepoint(mouse_pos):
                    restart_game()

        # Keyboard
        if event.type == pygame.KEYDOWN:

            if game_state == "gameover":

                if event.key == pygame.K_r:
                    restart_game()

    # Gameplay
    if game_state == "playing":

        keys = pygame.key.get_pressed()

        # Player movement
        if keys[pygame.K_LEFT] and player_x > 70:
            player_x -= player_speed

        if keys[pygame.K_RIGHT] and player_x < WIDTH-130:
            player_x += player_speed

        # Enemy movement
        enemy_y += enemy_speed

        # Respawn enemy
        if enemy_y > HEIGHT:

            enemy_y = -150
            enemy_x = random.randint(
                100,
                WIDTH-160
            )

            score += 1
            enemy_speed += 0.2

        # Collision
        player_rect = pygame.Rect(
            player_x,
            player_y,
            player_width,
            player_height
        )

        enemy_rect = pygame.Rect(
            enemy_x,
            enemy_y,
            enemy_width,
            enemy_height
        )

        if player_rect.colliderect(enemy_rect):
            game_state = "gameover"

    # Background
    screen.fill(GRAY)

    # Road
    pygame.draw.rect(
        screen,
        BLACK,
        (70,0,360,HEIGHT)
    )

    # Road animation
    line_y += 10

    if line_y > HEIGHT:
        line_y = 0

    for i in range(0,HEIGHT,120):

        pygame.draw.rect(
            screen,
            WHITE,
            (240,i+line_y,20,70)
        )

    # MENU SCREEN
    if game_state == "menu":

        title = font.render(
            "CAR RACING GAME",
            True,
            YELLOW
        )

        controls = small_font.render(
            "Use ← and → keys",
            True,
            WHITE
        )

        # Hover effect
        mouse = pygame.mouse.get_pos()

        if start_button.collidepoint(mouse):
            color = LIGHT_GREEN
        else:
            color = GREEN

        pygame.draw.rect(
            screen,
            color,
            start_button,
            border_radius=12
        )

        start_text = small_font.render(
            "START GAME",
            True,
            WHITE
        )

        screen.blit(title,(75,250))
        screen.blit(controls,(150,310))
        screen.blit(
            start_text,
            (button_x+35, button_y+18)
        )

    # PLAY SCREEN
    elif game_state == "playing":

        screen.blit(
            player_car,
            (player_x,player_y)
        )

        screen.blit(
            enemy_car,
            (enemy_x,enemy_y)
        )

        score_text = font.render(
            f"Score: {score}",
            True,
            YELLOW
        )

        screen.blit(score_text,(20,20))

    # GAME OVER SCREEN
    elif game_state == "gameover":

        screen.blit(
            player_car,
            (player_x,player_y)
        )

        screen.blit(
            enemy_car,
            (enemy_x,enemy_y)
        )

        game_over = font.render(
            "GAME OVER",
            True,
            RED
        )

        restart = small_font.render(
            "Press R to Restart",
            True,
            WHITE
        )

        final_score = small_font.render(
            f"Final Score: {score}",
            True,
            YELLOW
        )

        screen.blit(game_over,(130,280))
        screen.blit(restart,(135,350))
        screen.blit(final_score,(160,390))

    pygame.display.update()

pygame.quit()