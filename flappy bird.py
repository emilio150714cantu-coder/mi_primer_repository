import pygame
import random

pygame.init()
screen=pygame.display.set_mode((800,550))

pygame.display.set_caption('flappy bird')

ejecutando = True
x_pajaro = 250
y_pajaro = 200
x_tuberias = 600
y_tuberias = 500  
y_tuberias2 = y_tuberias-550
hitbox_pajaro_x = x_pajaro-24
hitbox_pajaro_y = y_pajaro-24  


            

while ejecutando:   
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False
    screen.fill((173, 216, 230))
    pygame.draw.circle(screen, (255,255,0), (x_pajaro,y_pajaro), (24))
    pygame.draw.rect(screen, (0,255,0), (x_tuberias,y_tuberias,80,350))
    pygame.draw.rect(screen, (0,255,0), (x_tuberias,y_tuberias2,80,350))
    hitbox_pajaro=pygame.Rect((hitbox_pajaro_x,hitbox_pajaro_y), (48,48))
    hitbox_tuberia_abajo=pygame.Rect((x_tuberias,y_tuberias), (80,350))
    hitbox_tuberia_arriba=pygame.Rect((x_tuberias,y_tuberias2), (80,350))
     

    y_pajaro += 1
    x_tuberias -= 0.5
    hitbox_pajaro_x = x_pajaro-24
    hitbox_pajaro_y = y_pajaro-24  



    teclas = pygame.key.get_pressed()

    if teclas[pygame.K_SPACE]:
        y_pajaro -= 2
    
    if x_tuberias == -80:
        x_tuberias = 880
        y_tuberias = random.randint(250,500)
        y_tuberias2 = y_tuberias-550

    
    if y_pajaro >= 524  :
        ejecutando = False

    respuesta=hitbox_pajaro.colliderect(hitbox_tuberia_abajo)
    respuesta2=hitbox_pajaro.colliderect(hitbox_tuberia_arriba)

    if respuesta == True:
        ejecutando = False
    elif respuesta2 == True: 
        ejecutando = False 


    pygame.display.flip()  




    
  



    
   