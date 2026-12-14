import pygame
import random
pygame.init()
width = 800
height = 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Viji game")
black = (0,0,0)
snake_x=300
snake_y=300
snake_speed=10
snake_size=30
snake_color=(0,255,0)
food_color=(255,0,0)
food_x=450
food_y=300
snake_body =[
[snake_x,snake_y],[snake_x-30,snake_y],[snake_x-60,snake_y] ,[snake_x-90, snake_y],
    [snake_x-120, snake_y]]
direction = "RIGHT"
clock = pygame.time.Clock()
running = True
game_over = False
paused = False
score = 0
file=open("highscore.txt","r")
high_score = int(file.read())
file.close()
food_x=random.randrange(0, 770, 30)
food_y=random.randrange(0, 570, 30)
font = pygame.font.SysFont("Arial", 40)
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                paused=not paused
            if event.key == pygame.K_r:
                if game_over:
                    game_over = False
                    paused=False
                    snake_x=300
                    snake_y=300
                    snake_body=[[300,300],
                                [270,300],
                                [240,300],
                                [210,300],
                                [180,300]]
                    direction = "RIGHT"
                    score = 0
            if event.key == pygame.K_RIGHT:
                direction = "RIGHT"
            if event.key == pygame.K_LEFT:
                direction = "LEFT"
            if event.key == pygame.K_UP:
                direction = "UP"
            if event.key == pygame.K_DOWN:
                direction = "DOWN"
    snake_body.insert(0, [snake_x,snake_y])
    snake_rect = pygame.Rect(snake_x, snake_y, snake_size, snake_size)
    food_rect = pygame.Rect(food_x, food_y, snake_size, snake_size)
    if snake_rect.colliderect(food_rect):
        print("food is eaten!")
        score +=1
    if score > high_score:
        high_score = score
        file=open("highscore.txt","w")
        file.write(str(high_score))
        file.close()
        snake_speed+=1
        food_x = random.randrange(0, 770, 30)
        food_y = random.randrange(0, 570, 30)
    else:
        snake_body.pop()
    if not game_over and not paused:
        if direction == "RIGHT":
            snake_x+=snake_speed
        if direction == "LEFT":
            snake_x-=snake_speed
        if direction == "UP":
            snake_y-=snake_speed
        if direction == "DOWN":
            snake_y+=snake_speed
        if snake_x>=800:
            snake_x=0
        if snake_x<0:
            snake_x=770
        if snake_y>=600:
            snake_y=0
        if snake_y<0:
            snake_y=570
        if not paused and not game_over:
            for block in snake_body[1:]:
                if snake_x==block[0] and snake_y==block[1]:
                    game_over = True
    screen.fill(black)
    score_text=font.render("Score : " + str(score), True, (255,255,255))
    screen.blit(score_text,(10,10))
    high_score_text=font.render("High Score : " + str(high_score), True, (255,255,0))
    screen.blit(high_score_text,(10,60))
    if paused:
        paused_text = font.render("PAUSED", True, (255,255,0))
        screen.blit(paused_text,(320,250))
        if game_over:
            game_over_text=font.render("GAME OVER", True, (255,0,0))
            screen.blit(game_over_text,(280,250))
            final_score_text=font.render("Final Score : " + str(score), True, (255,255,255))
            screen.blit(final_score_text,(250,310))
    pygame.draw.rect(screen,food_color,(food_x,food_y,snake_size,snake_size))
    for block in snake_body:
        pygame.draw.rect(screen,snake_color,(block[0],block[1],snake_size,snake_size))
    pygame.display.update()
    clock.tick(10)
pygame.quit()
print("Game ended")


