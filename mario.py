import pygame as pg
import os
import csv

pg.init()

#definice cest, ktere kod bude vyuzivat
main_dir = os.path.split(os.path.abspath(__file__))[0]
data_dir = os.path.join(main_dir)


#settings okna
WIDTH, HEIGHT = 1080, 720
window = pg.display.set_mode((WIDTH, HEIGHT))
pg.display.set_caption("Mario")

clock = pg.time.Clock()
FPS = 60

#game variables
GRAVITY = 0.35
SCROLL_THRESHOLD = 406
ROWS = 15
COLS = 211
TILE_SIZE = 480 // ROWS
TILE_TYPES = 39
screen_scroll = 0
level = 1

#colors
BLUE = (92, 148, 252)
RED = (255, 0, 0)
TEAL = (146, 253, 242)
BROWN = (121, 85, 47)
GREEN = (102, 255, 85)
PURPLE = (137, 85, 255)
YELLOW = (239, 255, 85)
ORANGE = (255, 176, 85)
BLACK = (0,0,0)
WHITE = (255, 255, 255)
AZURE = (240,255,255)
LAVENDER = (230,230,250)
SEA_SHELL = (255,245,238)
MINT_CREAM = (245,255,250)
HOT_PINK = (255,105,180)
CHOCOLATE = (210,105,30)
BEIGE = (245,245,220)
PAULS_COLOR = (26, 222, 92)

def load_image(name, scale=1):
    fullname = os.path.join(data_dir, name)
    image = pg.image.load(fullname)

    size = image.get_size()
    size = (size[0] * scale, size[1] * scale)
    image = pg.transform.scale(image, size)

    return image.convert_alpha()

#load images
#store them in a list
img_list = []
for x in range(TILE_TYPES):
    img = load_image(f'graphics/tile/{x}.png', (TILE_SIZE//16))
    img_list.append(img)

#funkce pro bykresleni okna
def draw_window():
    pg.display.update()
    window.fill(BLUE)

#load music
pg.mixer.init()
pg.mixer.music.load(f'sound/level-music/level{level}.mp3')
pg.mixer.music.set_volume(0.5)  
pg.mixer.music.play(-1)#-1 znamena nekonecny loop

#load sound effects
sound_jump_small = pg.mixer.Sound('sound/sound-effects/jump-small.wav')
sound_bump = pg.mixer.Sound('sound/sound-effects/bump.wav')

#definice akčních kláves hráče
moving_left = False
moving_right = False


class World():
    def __init__(self):
        self.obsatacle_list = []

    def process_data(self, data):
        for y, row in enumerate(data):
            for x, tile in enumerate(row):
                if tile >= 0:
                    img = img_list[tile]
                    img_rect = img.get_rect()
                    img_rect.x = TILE_SIZE * x
                    img_rect.y = TILE_SIZE * y
                    tile_data = (img, img_rect)
                    if tile >= 0 and tile <= 7:
                        self.obsatacle_list.append(tile_data)
                    if tile == 8 or tile == 9:#create monster
                        pass
                    if tile == 10:#create player
                        player = Mob('player', x * TILE_SIZE, TILE_SIZE * y, 2, 4)
                    if tile >= 11 and tile <= 38:
                        decoration = Decoration(img, x * TILE_SIZE, y * TILE_SIZE)
                        decoration_group.add(decoration)
        return player   

    def draw(self):
        for tile in self.obsatacle_list:
            tile[1].x += screen_scroll
            window.blit(tile[0], tile[1])

class Decoration(pg.sprite.Sprite):
    def __init__(self, img, x, y):
        pg.sprite.Sprite.__init__(self)
        self.image = img
        self.rect = self.image.get_rect()
        self.rect.midtop = (x + TILE_SIZE // 2 , y)
    
    def update(self):
        self.rect.x += screen_scroll

class Mob(pg.sprite.Sprite):
    def __init__(self, character_type, x, y, scale, speed):
        pg.sprite.Sprite.__init__(self)# pujcim si nejake funkcionality z sprite knihovny 
        self.alive = True
        self.in_middle = False
        self.character_type = character_type

        self.speed = 0
        self.max_speed = speed
        self.moving = False
        self.acceleration = 0.06
        self.deceleration = 0.08
        self.direction = 1

        self.frame_index = 0
        self.velocity_y = 0
        self.action = 0
        self.jump = False
        self.in_air = True
        self.update_time = pg.time.get_ticks()
        self.animation_list = []
        temp_list = []
        for i in range(2):
            img = load_image(f'graphics/{character_type}/Idle/{i}.png', scale)
            temp_list.append(img)
        self.animation_list.append(temp_list)
        temp_list = []
        for i in range(3):
            img = load_image(f'graphics/{character_type}/Run/{i}.png', scale)
            temp_list.append(img)
        self.animation_list.append(temp_list)
        temp_list = []
        for i in range(1):
            img = load_image(f'graphics/{character_type}/Jump/{i}.png', scale)
            temp_list.append(img)
        self.animation_list.append(temp_list)
        self.image = self.animation_list[self.action][self.frame_index]
        self.rect = img.get_rect()
        self.width = self.rect.size[0]
        self.height = self.rect.size[1]
        self.flip = False
        self.rect.x = x
        self.rect.y = y

    def move(self, moving_left, moving_right):
        #reset movement variables
        screen_scroll = 0
        dx = 0
        dy = 0

        #upresneni smeru a zrychleni
        if moving_left or moving_right:
            self.moving = True
            if moving_left:
                self.direction = -1
            else:
                self.direction = 1

        def update_direction():
            pass

        #dynamic speed
        def accelerate(current_speed, acceleration, max_speed):
            new_speed = current_speed + acceleration
            return min(new_speed, max_speed)

        def decelerate(current_speed, deceleration):
            new_speed = current_speed - deceleration
            return max(new_speed, 0)
        
        if self.moving and moving_left or moving_right:
            #acceleration
            self.speed = accelerate(self.speed, self.acceleration, self.max_speed)
        else:
            self.speed = decelerate(self.speed, self.deceleration)
            if self.speed <= 0:
                self.moving = False

        # pohyb
        if self.moving and self.direction == -1:
            dx -= self.speed
            self.flip = True
        if self.moving and self.direction == 1:
            self.flip = False
            dx += self.speed
        
        #jump
        if self.jump == True:
            self.velocity_y = -10
            self.jump = False
            self.in_air = True

        #effect of gravity
        self.velocity_y += GRAVITY
        if self.velocity_y > 10:
                self.velocity_y = 10
        dy += self.velocity_y

        #check collision
        for tile in level.obsatacle_list:
            #check in x direction
            if tile[1].colliderect(self.rect.x + dx, self.rect.y, self.width, self.height):
                dx = 0
            #check in y direction
            if tile[1].colliderect(self.rect.x, self.rect.y + 1 +dy, self.width, self.height):
                if self.velocity_y < 0:
                    sound_bump.play()
                    self.velocity_y = 0
                    dy = tile[1].bottom - self.rect.top
                elif self.velocity_y >= 0:
                    self.velocity_y = 0
                    self.in_air = False
                    dy = tile[1].top - self.rect.bottom

        #update rectangle
        self.rect.x += dx
        self.rect.y += dy

        #update scroll based on player postition
        if self.character_type == 'player':
            if self.rect.right >= 436:
                self.in_middle = True
            if self.in_middle:
                if self.rect.right > WIDTH - SCROLL_THRESHOLD or self.rect.left < SCROLL_THRESHOLD // 4:           #self.rect.right > WIDTH - SCROLL_THRESHOLD or self.rect.left < SCROLL_THRESHOLD
                    self.rect.right -= dx
                    screen_scroll = -dx

        return screen_scroll

    def update_animation(self):
        ANIMATION_TEMPO = 165
        #aktualizace image v zavislosti na cislu snimku
        self.image = self.animation_list[self.action][self.frame_index]
        #ubehlo dost casu od posledniho update?
        if pg.time.get_ticks() - self.update_time > ANIMATION_TEMPO:
            self.update_time = pg.time.get_ticks()
            self.frame_index += 1
        #if animation has run out reset back to the start
        if self.frame_index >= len(self.animation_list[self.action]):
            self.frame_index = 0

    def update_action(self, new_action):
        #if the new action is different to the previous one
        if new_action != self.action:
            self.action = new_action
            #update animation settings, aby kazda nova animace zacinala vzdy odznovu
            self.frame_index = 0
            self.update_time = pg.time.get_ticks()

    def draw(self):
        window.blit(pg.transform.flip(self.image, self.flip, False), self.rect)

#create sprite groups
decoration_group = pg.sprite.Group()        

#zelva = Mob('zelva', 400, 400, 3, 1)
#houba = Mob('houba', 400, 200, 3, 1)

#empty tile list
world_data = []
for x in range(ROWS):
    row = [-1] * COLS
    world_data.append(row)
#load in level data
with open(f'level{level}_data.csv', newline='') as csvfile:
    reader = csv.reader(csvfile, delimiter=',')
    for x, row in enumerate(reader):
        for y, tile in enumerate(row):
            world_data[x][y] = int(tile)

level = World()
player = level.process_data(world_data)

run = True
while run:

    #update background
    draw_window()
    #draw level map
    level.draw()

    #update and drwa groups
    decoration_group.update()
    decoration_group.draw(window)

    #vraci seznam vsech udalosti, kterymi symcka prochazi
    for event in pg.event.get():        
        #zavrit hru
        if event.type == pg.QUIT:
            run = False
        #keyboard presses
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_a:
                moving_left = True
            if event.key == pg.K_d:
                moving_right = True
            if event.key == pg.K_w and player.alive and not player.in_air:
                sound_jump_small.play()
                player.jump = True
            if event.key == pg.K_LSHIFT:
                player.max_speed += 1
            if event.key == pg.K_ESCAPE:
                run = False

        #keyboard button released
        if event.type == pg.KEYUP:
            if event.key == pg.K_a:
                moving_left = False
            if event.key == pg.K_d:
                moving_right = False
            if event.key == pg.K_LSHIFT:
                player.max_speed -= 1

    player.update_animation()
    player.draw()
    """zelva.update_animation()
    zelva.draw()
    houba.update_animation()
    houba.draw()"""

    #update player actions
    if player.alive:
        if player.moving:            
            player.update_action(1)#1 znamena Run
        else:
            player.update_action(0)#0 znamena Idle
        if player.in_air == True:
            player.update_action(2)#2 je jump
        screen_scroll = player.move(moving_left, moving_right)
           
    clock.tick(FPS)

pg.quit()