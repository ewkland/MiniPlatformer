import pygame
from pygame.examples.sprite_texture import sprite

pygame.init()

width = 800
height = 800

clock = pygame.time.Clock()
fps = 60

display = pygame.display.set_mode((width, height))
pygame.display.set_caption("Platformer")

sprite_bg = pygame.image.load("images/bg6.png")
bg_rect = sprite_bg.get_rect()

class Hero:
    def __init__(self, name):
        self.name = name
        self.lives = 3
        self.level = 1
        self.image = pygame.image.load("images/player1.png")
        self.image = pygame.transform.scale(self.image, (50, 70))
        self.rect = self.image.get_rect()
        self.rect.x = 100
        self.rect.y = 800 - 120
        self.direction = 1
        self.speed = 5


    def update(self, surface):
        self.rect.x += self.speed * self.direction # walk

        if self.rect.right >= 800 or self.rect.left <= 0: # povorot
            self.direction *= -1

        surface.blit(self.image, self.rect) # otrisovka

# Создаём героя
hero1 = Hero("frog")

# Игровой цикл
running = True
while running:
    clock.tick(fps)

    display.blit(sprite_bg, bg_rect)
    hero1.update(display)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.update()

# class Car:
#     def __init__(self, brand, model, year):
#         self.brand = brand
#         self.model = model
#         self.year = year
#
# my_car = Car("Toyota", "Camry", 2020)
# print("Автомобиль:", my_car.brand, my_car.model, my_car.year)
pygame.quit()