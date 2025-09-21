# Импорт библиотек
from random import randint


number = randint(1, 20)
print('Угадайте число от 1 до 20')

while True:
    guess = int(input('Введите число: '))
    if guess < number:
        print('Ваше лисло меньше того, что загадано.')
    elif guess > number:
        print('Ваше число больше того что загадано.')
    elif guess == number:
        print('Отличная интуиция! Вы угадали число :-)')    