from ursina import *
from ursina.prefabs.editor_camera import EditorCamera
import json

app = Ursina()

EditorCamera()

objects = []

def place_block():
    block = Entity(
        model='cube',
        color=color.gray,
        scale=1,
        position=mouse.world_point,
        collider='box'
    )
    objects.append(block)

def save_map():
    data = []
    for obj in objects:
        data.append({
            'x': obj.x,
            'y': obj.y,
            'z': obj.z,
            'scale_x': obj.scale_x,
            'scale_y': obj.scale_y,
            'scale_z': obj.scale_z
        })

    with open('map.json', 'w') as f:
        json.dump(data, f, indent=4)

    print("Map saved!")

def input(key):
    if key == 'left mouse down':
        place_block()

    if key == 's':
        save_map()

app.run()
