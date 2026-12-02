import pgzrun
import random
from pgzero.keyboard import keyboard
from pgzero.actor import Actor

# 512.4 mb
# Игровое окно
cell = Actor('grow')
cell1 = Actor('rock')
cell2 = Actor("rock2")
cell3 = Actor("rock3")
size_w = 10 # Ширина поля в клетках
size_h = 12 # Высота поля в клетках
WIDTH = cell.width * size_w
HEIGHT = cell.height * size_h

tiles = {
    0: cell,
    1: cell1,
    2: cell2,
    3: cell3
}

win = 0
mode = "game"
colli = 0
kills = 0
TITLE = "Heroes and crystals"
FPS = 30 
game_map = (
   (0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
    (0, 1, 1, 2, 1, 3, 2, 1, 2, 0),
     (0, 1, 1, 2, 1, 3, 3, 1, 3, 0),
     (0, 1, 1, 1, 2, 1, 1, 1, 1, 0),
     (0, 1, 3, 2, 1, 1, 3, 1, 3, 0),
     (0, 1, 1, 1, 1, 3, 1, 1, 1, 0),
     (0, 1, 1, 2, 3, 1, 1, 2, 1, 0),
     (0, 1, 2, 1, 1, 3, 1, 1, 3, 0),
     (0, 1, 3, 2, 1, 1, 3, 1, 2, 0),
     (0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
     (-1, -1, -1, -1, -1, -1, -1, -1, -1, -1),
     (-1, -1, -1, -1, -1, -1, -1, -1, -1, -1),
 )

class Hero:
    def __init__(self,health,attack,experience,img,top,left):
        self.health = health
        self.attack = attack
        self.experience = experience
        self.img = Actor(img,size=(35,35))
        self.img.y = top
        self.img.x = left


class Enemy:
    def __init__(self,img):
        x = random.randint(1, 7) * cell.width
        y = random.randint(1, 7) * cell.height
        self.img = Actor(img, topleft = (x, y),size=(35,35))
        self.img.health = random.randint(min_h, max_h)
        self.img.attack = random.randint(min_ap,max_ap)
        self.img.bonus = random.randint(0, 2)
        


#Главный герой
char = Hero(100,
            5,
            0,
            "hero",
            cell.height + cell.height / 2,
            cell.width + cell.width / 2)
#Второй герой
second_char = Hero(100,
                   5,
                   0,
                   "second_hero_left",
                   cell.height + cell.height / 2,
                   cell.width * (size_w - 2) + cell.width / 2)
#Генерация врагов
enemies =  []
second_enemies =  []

#Максимальный\минимальный уровень здоровья врагов
min_h = 10
max_h = 15
#Максимальный\минимальный уровень атаки врагов
min_ap = 5
max_ap = 10

level = 1
#Отрисовка врагов
def enemies_generate(list_of_enemies : list,img_name : str) -> None:
    global mode
    for i in range(6):
        enemy = Enemy(img_name)
        list_of_enemies.append(enemy.img)


enemies_generate(enemies,"diamond")
enemies_generate(second_enemies, "second_enemy")

# Бонусы
hearts = []
swords = []   

#Отрисовка карты
def game_map_draw() -> None:
    for i, row in enumerate(game_map):
        y = cell.height * i
        for j, val in enumerate(row):
            tile = tiles.get(val)
            if tile:
                tile.left = cell.width * j
                tile.top = y
                tile.draw()

#Отрисовка
def draw():
    if mode == 'game':
        screen.fill("#2f3542")
        game_map_draw()
        char.img.draw()
        second_char.img.draw()
        #Отрисовка здоровья и атаки первого героя
        screen.draw.text("HP:", center=(25, 525), color = 'blue', fontsize = 20)
        screen.draw.text(str(char.health), center=(75, 525), color = 'white', fontsize = 20)
        screen.draw.text("AP:", center=(375, 525), color = 'blue', fontsize = 20)
        screen.draw.text(str(char.attack), center=(425, 525), color = 'white', fontsize = 20)
        screen.draw.text("EX:",center=(WIDTH/2 - 50,525),color = 'blue',fontsize = 20)
        screen.draw.text(str(char.experience),center=(WIDTH/2,525),color = 'yellow',fontsize = 20)
        #Отрисовка здоровья и атаки второго героя
        screen.draw.text("HP:", center=(25, 545), color = 'green', fontsize = 20)
        screen.draw.text(str(second_char.health), center=(75, 545), color = 'white', fontsize = 20)
        screen.draw.text("AP:", center=(375, 545), color = 'green', fontsize = 20)
        screen.draw.text(str(second_char.attack), center=(425, 545), color = 'white', fontsize = 20)
        screen.draw.text("EX:",center=(WIDTH/2 - 50,545),color = 'green',fontsize = 20)
        screen.draw.text(str(second_char.experience),center=(WIDTH/2,545),color = 'yellow',fontsize = 20)
        for enemy in enemies:
            enemy.draw()
            #Отрисовка здоровья врага
            screen.draw.text(str(enemy.health), topleft=(enemy.x + 5, enemy.y - 30), color='white', fontsize=18)
        for enemy in second_enemies:
            enemy.draw()
            screen.draw.text(str(enemy.health), topleft=(enemy.x + 5, enemy.y - 30), color='white', fontsize=18)
        #отрисовка бонусов
        for heart in hearts:
            heart.draw()
        for sword in swords:
            sword.draw()
        
    #Окно победы или поражения    
    elif mode == "end":
        screen.fill("#2f3542")
        if win == 1:
            screen.draw.text("Победа!", center=(WIDTH/2, HEIGHT/2), color = 'blue' if char.experience >= 5000 else 'green', fontsize = 46)
        else:
            screen.draw.text("Поражение!", center=(WIDTH/2, HEIGHT/2), color = 'white', fontsize = 46)
        screen.draw.text("Нажмите ENTER для рестарта", center=(WIDTH / 2, HEIGHT / 2 + 50), color='yellow', fontsize=24)


#Управление
def on_key_down(key):
    global colli, mode, win, kills
    if mode != "game":
        return
    old_x = char.img.x
    old_y = char.img.y
    second_old_x = second_char.img.x
    second_old_y = second_char.img.y
# Управление первым персонажем
    if keyboard.d and char.img.x + cell.width < WIDTH - cell.width:
        char.img.x += cell.width
        char.img.image = 'hero'
    elif keyboard.a and char.img.x - cell.width >= cell.width:
        char.img.x -= cell.width
        char.img.image = 'hero_left'
    elif keyboard.s and char.img.y + cell.height < HEIGHT - cell.height * 2:
        char.img.y += cell.height
    elif keyboard.w and char.img.y - cell.height >= cell.height:
        char.img.y -= cell.height
    if char.img.colliderect(second_char.img):
        char.img.x = old_x
        char.img.y = old_y
# Управление вторым персонажем
    if keyboard.right and second_char.img.x + cell.width < WIDTH - cell.width:
        second_char.img.x += cell.width
        second_char.img.image = 'second_hero'
    elif keyboard.left and second_char.img.x - cell.width >= cell.width:
        second_char.img.x -= cell.width
        second_char.img.image = 'second_hero_left'
    elif keyboard.up and second_char.img.y - cell.height >= cell.height:
        second_char.img.y -= cell.height
    elif keyboard.down and second_char.img.y + cell.height < HEIGHT - cell.height * 2:
        second_char.img.y += cell.height
    if second_char.img.colliderect(char.img):
        second_char.img.x = second_old_x
        second_char.img.y = second_old_y

    #Столкновение с врагами
    enemy_index = char.img.collidelist(enemies)
    if enemy_index != -1:
        char.img.x = old_x
        char.img.y = old_y
        colli = 1
        enemy = enemies[enemy_index]
        enemy.health -= char.attack
        char.health -= enemy.attack
        if enemy.health <= 0:
            char.experience += 100
            kills += 1
            #Добавление бонусов
            if enemy.bonus == 1:
                heart = Actor('heart')
                heart.pos = enemy.pos
                hearts.append(heart)
            elif enemy.bonus == 2:
                sword = Actor('sword')
                sword.pos = enemy.pos
                swords.append(sword)
            enemies.pop(enemy_index)

    #Столкновение второго героя с врагами
    second_enemy_index = second_char.img.collidelist(second_enemies)
    if second_enemy_index != -1:
        second_char.img.x = second_old_x
        second_char.img.y = second_old_y
        colli = 1
        second_enemy = second_enemies[second_enemy_index]
        second_enemy.health -= second_char.attack
        second_char.health -= second_enemy.attack
        if second_enemy.health <= 0:
            second_char.experience += 100
            kills += 1
            #Добавление бонусов
            if second_enemy.bonus == 1:
                heart = Actor('heart')
                heart.pos = second_enemy.pos
                hearts.append(heart)
            elif second_enemy.bonus == 2:
                sword = Actor('sword')
                sword.pos = second_enemy.pos
                swords.append(sword)
            second_enemies.pop(second_enemy_index)
    

#Логика победы или поражения
def victory() -> None:
    global mode, win, level, max_h, max_ap, min_ap, min_h
    if kills >= 20 and level == 1:
        level +=1
        char.health = 120
        second_char.health = 120
    if level == 2:
        min_h = 15
        max_h = 20
        max_ap = 15
        min_ap = 10
    if char.experience >= 5000 or second_char.experience >= 5000:
        mode = "end"
        win = 1
    elif char.health <= 0 or second_char.health <= 0:
        mode = "end"
        win = -1


#Логика бонусов
def update(dt):
    global mode, win, enemies, hearts, swords, second_enemies, kills, level, min_h, min_ap, max_h, max_ap
    victory()
    for i in range(len(hearts)):
        if char.img.colliderect(hearts[i]):
            health_bonus = random.randint(10,20)
            char.health += health_bonus
            hearts.pop(i)
            break
        elif second_char.img.colliderect(hearts[i]):
            health_bonus = random.randint(10,20)
            second_char.health += health_bonus
            hearts.pop(i)
            break
        
    for i in range(len(swords)):
        if char.img.colliderect(swords[i]):
            sword_bonus = random.randint(5,15)
            char.attack += sword_bonus
            swords.pop(i)
            break
        elif second_char.img.colliderect(swords[i]):
            sword_bonus = random.randint(5,15)
            second_char.attack += sword_bonus
            swords.pop(i)
            break
    if len(enemies) <= 3:
            enemy = Enemy("diamond")
            enemies.append(enemy.img)
    if len(second_enemies) <= 3:
            second_enemy = Enemy("second_enemy")
            second_enemies.append(second_enemy.img)

    if mode == 'end' and keyboard.RETURN:
        mode = 'game'
        char.img.y = cell.height + cell.height / 2
        char.img.x = cell.width + cell.width / 2
        char.health = 100
        char.attack = 5
        enemies = []
        second_enemies = []
        second_char.img.y = cell.height + cell.height / 2
        second_char.img.x = cell.width * (size_w - 2) + cell.width / 2
        second_char.health = 100
        second_char.attack = 5
        hearts = []
        swords = []
        win = 0
        kills = 0
        enemies_generate(enemies, "diamond")
        enemies_generate(second_enemies, "second_enemy")
        char.experience = 0
        second_char.experience = 0
        level = 1
        min_h, max_h = 10, 15
        min_ap, max_ap = 5, 10


pgzrun.go()
