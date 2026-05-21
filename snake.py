import pygame
import random
import queue

pygame.init()

black = (0, 0, 0)
white = (255, 255, 255)
red = (213, 50, 80)
green = (0, 255, 0)
blue = (50, 153, 213)
yellow = (255, 255, 0)
pink = (255, 0, 255)

diswidth = 1000
disheight = 800

dis = pygame.display.set_mode((diswidth, disheight))
pygame.display.set_caption("Snake")

snakeblock = 20
snakespeed = 15

background = pygame.image.load("background.png")
background = pygame.transform.scale(background, (diswidth, disheight))

snake_img = pygame.image.load("01_image.png")
snake_img = pygame.transform.scale(snake_img, (snakeblock, snakeblock))
snake_img.set_colorkey(pink)

compass = {"left": [-snakeblock, 0, "left"], "right": [snakeblock, 0, "right"], "up": [0, -snakeblock, "up"], "down": [0, snakeblock, "down"]}

clock = pygame.time.Clock()
Q = queue.Queue(maxsize=10)

font_style = pygame.font.SysFont("bahnschrift", 25)
score_font = pygame.font.SysFont("comicsansms", 35)

def yourscore(score):
    value = score_font.render(f"Score: {score}", True, yellow)
    dis.blit(value, [0, 0])

def oursnake(snakeblock, snakelist):
    for x in snakelist:
        dis.blit(snake_img, (x[0], x[1]))

def message(msg, color):
    mesg = font_style.render(msg, True, color)
    dis.blit(mesg, [diswidth/10, disheight/1.2])

def gameLoop():
    game_over = False
    game_close = False

    direction = (" ")

    x1 = diswidth / 2
    y1 = disheight / 2

    x1_change = 0
    y1_change = 0

    snakelist = []
    snakelength = 1

    foodx = round(random.randrange(0, diswidth - snakeblock) / snakeblock) * snakeblock
    foody = round(random.randrange(0, disheight - snakeblock) / snakeblock) * snakeblock


    while not game_over:
        while game_close == True:
            dis.blit(background, (0, 0))
            pygame.HWSURFACE
            message("You lost! Press Q to quit or C to play again", red)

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
                if event.key == pygame.K_LEFT and direction != "right":
                    Q.put("left")
                elif event.key == pygame.K_RIGHT and direction != "left":
                    Q.put("right")
                elif event.key == pygame.K_UP and direction != "down":
                    Q.put("up")
                elif event.key == pygame.K_DOWN and direction != "up":
                    Q.put("down")

        if Q.empty() is False:
            next_command = Q.get()
            if next_command == "left" and direction != "right":
                x1_change, y1_change, direction = compass["left"]
            elif next_command == "right" and direction != "left":
                x1_change, y1_change, direction = compass["right"]
            elif next_command == "up" and direction != "down":
                x1_change, y1_change, direction = compass["up"]
            elif next_command == "down" and direction != "up":
                x1_change, y1_change, direction = compass["down"]
            pygame.display.update()

        x1 += x1_change
        y1 += y1_change

        if x1 >= diswidth:
            x1 = 0
        elif x1 < 0:
            x1 = diswidth - snakeblock

        if y1 >= disheight:
            y1 = 0
        elif y1 < 0:
            y1 = disheight - snakeblock

        dis.blit(background, (0, 0))
        pygame.draw.rect(dis, green, [foodx, foody, snakeblock, snakeblock])
        pygame.display.update()

        snakehead = [x1, y1]
        snakelist.append(snakehead)
        if len(snakelist) > snakelength:
            del snakelist[0]
        for x in snakelist[:-1]:
            if x == snakehead:
                game_close = True

        oursnake(snakeblock, snakelist)
        yourscore(snakelength - 1)
        pygame.display.update()


        if x1 == foodx and y1 == foody:
            foodx = round(random.randrange(0, diswidth - snakeblock) / snakeblock) * snakeblock
            foody = round(random.randrange(0, disheight - snakeblock) / snakeblock) * snakeblock
            snakelength += 1
        clock.tick(snakespeed)

    pygame.quit()
    quit()
gameLoop()