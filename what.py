import pygame
pygame.init()
Screen = pygame.display.set_mode((650,650))
pygame.display.set_caption("GROW GROW CIRCLES")

class circle():
    def __init__(self,radius,color,c):
        self.radius = radius
        self.color = color
        self.c = c

    def draw_circle(self):
        pygame.draw.circle(Screen,self.color,self.c,self.radius,3)

C1 = circle(20,"red",(120,132))  
C1.draw_circle()  
pygame.display.update()
while True:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            pygame.quit()
      










while True:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            pygame.quit()