import pygame as pg
import settings as st

pg.init()

screen = pg.display.set_mode((st.w, st.h))
pg.display.set_caption("snake yff")
my_rect= pg.Rect(100, 100,st.f_w, st.f_h)
clock = pg.time.Clock()

running = True
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        keys = pg.key.get_pressed()
        
        # Check if specific keys are held down
        if keys[pg.K_LEFT]:
            my_rect.x -= st.speed
        if keys[pg.K_RIGHT]:
            my_rect.x += st.speed
        if keys[pg.K_UP]:
            my_rect.y -= st.speed
        if keys[pg.K_DOWN]:
            my_rect.y += st.speed

        # if event.type == pg.KEYDOWN:
        #     if event.key == pg.K_RIGHT:
        #         my_rect.x +=5
        #     if event.key == pg.K_LEFT:
        #         my_rect.x -=5
        #     if event.key == pg.K_UP:
        #         my_rect.y -=5
        #     if event.key == pg.K_DOWN:
        #         my_rect.y +=5


   


    screen.fill((st.background_color))
    pg.draw.rect(screen, st.f_color, my_rect)
    
    pg.display.flip()
    clock.tick(60)

pg.quit()