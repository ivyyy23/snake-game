import pygame
import random as rand
pygame.font.init()

width, height = 720,720
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Snake") 
bg = pygame.transform.scale(pygame.image.load("bg.jpg"), (width,height))

apple_size = 20

snake_size = 20
snake_spd = 20

Font1 = pygame.font.SysFont("bahnschrift", 40)
Font2 = pygame.font.SysFont("bahnschrift", 100)

def main():
    run = True

    clock = pygame.time.Clock()

    snake_dir_change = "right"

    snake_dir = snake_dir_change

    snake_bod = [[40,0],[20,0],[0,0]]

    snake_pos = [40,0]

    apple_pos = (rand.randrange(20,width-19))//20*20, (rand.randrange(0,height-19)//20)*20#1 cell = 20 px --> (720//20)--> 36 cells

    score = 0

    while run:
        clock.tick(10)
        
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                run = False
                break
        
        screen.blit(bg,(0,0))

        score_txt = Font1.render(f"Score:{score}",1,"white")
        screen.blit(score_txt, (0,0))

        key = pygame.key.get_pressed()

        if key[pygame.K_RIGHT]:
            snake_dir_change = "right"

        if key[pygame.K_LEFT]: 
            snake_dir_change = 'left'

        if key[pygame.K_UP]: 
            snake_dir_change = "up"
                
        if key[pygame.K_DOWN]: 
            snake_dir_change = "down"

        #cases for direction change
        if snake_dir_change == "right" and snake_dir!="left":
            snake_dir = "right"

        if snake_dir_change == "left" and snake_dir!="right":
            snake_dir = "left"

        if snake_dir_change == "up" and snake_dir!="down":
            snake_dir = "up"

        if snake_dir_change == "down" and snake_dir!="up":
            snake_dir = "down"

        if snake_dir == "right":
            snake_pos[0] += snake_spd

        if snake_dir == "left":
            snake_pos[0] -= snake_spd

        if snake_dir == "down":
            snake_pos[1] += snake_spd

        if snake_dir == "up":
            snake_pos[1] -= snake_spd

        hit = False

        if width - (snake_pos[0] + snake_size) < 0: #right border
            pygame.time.delay(300)
            hit = True
        elif snake_pos[0] < 0: #left border
            pygame.time.delay(300)
            hit = True
        elif snake_pos[1] < 0: #up
            pygame.time.delay(300)
            hit = True
        elif height - (snake_pos[1] + snake_size)< 0: #down
            pygame.time.delay(300)
            hit = True

        for part in snake_bod:
            if snake_pos[0] == part[0] and snake_pos[1] == part[1]:
                hit = True
                pygame.time.delay(300)

        for b in snake_bod:
            pygame.draw.rect(screen, (245, 122, 149), pygame.Rect(b[0], b[1], snake_size, snake_size))
            continue

        pygame.draw.rect(screen, (222, 78, 78), pygame.Rect(apple_pos[0],apple_pos[1], apple_size,apple_size))
        
        if hit:
            lost_txt = Font2.render("GAME OVER", 1, "white")
            screen.blit(lost_txt, (width/2 - lost_txt.get_width()/2, height/2 - lost_txt.get_height()/2) )

            pygame.display.update()
            pygame.time.delay(4000)
            break

        snake_bod.insert(0,list(snake_pos)) #head is now 1 cell ahead than it was earlier but this also adds a new block to snake body

        if snake_pos[0] == apple_pos[0] and snake_pos[1] == apple_pos[1]:
            apple_pos = (rand.randrange(0,width-19)//20)*20, (rand.randrange(0,height-19)//20)*20
            pygame.draw.rect(screen, (222, 78, 78), pygame.Rect(apple_pos[0],apple_pos[1], apple_size,apple_size))
            score += 1

        else:
            snake_bod.pop()

        pygame.display.update()

    pygame.quit()

if __name__=="__main__":
    main()
