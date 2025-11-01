import random
import pgzrun

WIDTH = 600
HEIGHT = 446

rocket1 = []
lines = []
game_over=False
next_rocket = 0

def rocket_draw():
    for i in range(10):    
        rocket = Actor("rocket")
        x = random.randint(80, 550)
        y = random.randint(80, 400)
        rocket.pos = x, y
        rocket1.append(rocket)

def draw():
    screen.blit("planet", (0, 0))
    num = 1
    for i in rocket1:
        screen.draw.text(str(num), (i.pos[0], i.pos[1] + 40))
        i.draw()
        num += 1
    if game_over:
        screen.fill("red")
        screen.draw.text("Game Over",(100,200))
    for j in lines:
        screen.draw.line(j[0], j[1], "green")

def on_mouse_down(pos):
    global lines, next_rocket
    if next_rocket < 10:
        if rocket1[next_rocket].collidepoint(pos):
            if next_rocket:
                lines.append((rocket1[next_rocket - 1].pos, rocket1[next_rocket].pos))
            next_rocket += 1
        else:
            lines = []
            next_rocket = 0
def time_up():
    global game_over
    game_over=True

clock.schedule(time_up,10.0)

rocket_draw()
pgzrun.go()
