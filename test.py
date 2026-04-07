from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

app = Ursina()

floor = Entity(model='cube', scale=(10,1,10), collider='box', texture='textures/Wood/Wood_01-256x256.png')

wall_left = Entity(model='cube', scale=(1,3,3), position=(-1,1.5,5), collider='box', texture='textures/Plaster/Plaster_06-256x256.png')
wall_right = Entity(model='cube', scale=(1,3,3), position=(1,1.5,5), collider='box', texture='textures/Plaster/Plaster_06-256x256.png')

lever = Entity(model='cube', scale=(0.3,1,0.3), position=(1.5,1, 2), color=color.red, collider='box', texture='textures/Metal/Metal_06-256x256.png')

player = FirstPersonController()

opened = False

def input(key):
    global opened
    if key == 'e':
        if distance(player.position, lever.position) < 2 and not opened:
            opened = True
            wall_left.animate_x(-3, duration=1)
            wall_right.animate_x(3, duration=1)

app.run()
