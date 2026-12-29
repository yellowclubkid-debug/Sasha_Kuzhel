# Подключение библиотек
import random
import pgzrun
# from pgzero.game import screen
from pygame.transform import smoothscale


WIDTH=900
HEIGHT=600
TITLE="Поймай подарок"
lives=3
score=0


# Добавление изображений
background=smoothscale(images.winter, (WIDTH, HEIGHT))
basket_pic=smoothscale(images.basket, (160, 60))
gift_pic=smoothscale(images.gift, (66, 66))

basket=basket_pic.get_rect(center=(450, 540))
gift=gift_pic.get_rect(center=(260, 100))


# Функция рисования
def draw():
    screen.blit(background, (0, 0))
    screen.blit(basket_pic, basket.topleft)
    screen.blit(gift_pic, gift.topleft)
    screen.draw.text(f"Подарки {score}/10", (24,10), fontsize=36, color="white")
    # screen.draw.text(f"{lives} жизней", (320, 10), fontsize=36, color="white")
    if lives==1:
        screen.draw.text(f"{lives} жизнь", (320, 10), fontsize=36, color="white")
    else:
        screen.draw.text(f"{lives} жизни", (320, 10), fontsize=36, color="white")
pgzrun.go()