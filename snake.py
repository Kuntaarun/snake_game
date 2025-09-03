import pygame
import time
import random

# Initialize pygame
pygame.init()

# Screen size
width, height = 600, 400
window = pygame.display.set_mode((width, height))
pygame.display.set_caption("🐍 Snake Game")

# Colors
white = (255, 255, 255)
black = (0, 0, 0)
red = (213, 50, 80)
green = (0, 255, 0)
blue = (50, 153, 213)

# Snake block & speed
snake_block = 10
snake_speed = 15
clock = pygame.time.Clock()

# Font
font_style = pygame.font.SysFont("bahnschrift", 25)

def message(msg, color, pos):
    mesg = font_style.render(msg, True, color)
    window.blit(mesg, pos)

def draw_snake(snake_block, snake_list):
    for x in snake_list:
        pygame.draw.rect(window, black, [x[0], x[1], snake_block, snake_block])

def gameLoop():
    game_over = False
    game_close = False

    # Snake start position
    x = width / 2
    y = height / 2
    dx, dy = 0, 0

    snake_list = []
    length = 1

    # Food position
    foodx = round(random.randrange(0, width - snake_block) / 10.0) * 10
    foody = round(random.randrange(0, height - snake_block) / 10.0) * 10

    while not game_over:

        while game_close:
            window.fill(blue)
            message("You Lost! Press Q-Quit or C-Play Again", red, [width/6, height/3])
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        gameLoop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    dx = -snake_block
                    dy = 0
                elif event.key == pygame.K_RIGHT:
                    dx = snake_block
                    dy = 0
                elif event.key == pygame.K_UP:
                    dy = -snake_block
                    dx = 0
                elif event.key == pygame.K_DOWN:
                    dy = snake_block
                    dx = 0

        # Update snake head
        x += dx
        y += dy

        # Check wall hit
        if x >= width or x < 0 or y >= height or y < 0:
            game_close = True

        window.fill(blue)
        pygame.draw.rect(window, green, [foodx, foody, snake_block, snake_block])

        snake_head = []
        snake_head.append(x)
        snake_head.append(y)
        snake_list.append(snake_head)
        if len(snake_list) > length:
            del snake_list[0]

        # Check snake hit itself
        for block in snake_list[:-1]:
            if block == snake_head:
                game_close = True

        draw_snake(snake_block, snake_list)
        message("Score: " + str(length - 1), white, [10, 10])

        pygame.display.update()

        # Check food eaten
        if x == foodx and y == foody:
            foodx = round(random.randrange(0, width - snake_block) / 10.0) * 10
            foody = round(random.randrange(0, height - snake_block) / 10.0) * 10
            length += 1

        clock.tick(snake_speed)

    pygame.quit()
    quit()

# Start game
gameLoop()
