from ursina import *
from ursina.prefabs.editor_camera import EditorCamera
import json
import os
from materials import Materials as ms

GRID = 2

def snap(pos):
    return Vec3(
        round(pos.x / GRID) * GRID,
        round(pos.y / GRID) * GRID,
        round(pos.z / GRID) * GRID
    )

class Editor(Entity):
    def __init__(self):
        super().__init__()

        self.objects = []
        self.map_name = None
        self.current_tool = 'wall'

        EditorCamera()

        # Ground (mouse.world_point uchun)
        self.ground = Entity(
            model='plane',
            scale=100,
            collider='box',
            color=color.dark_gray
        )

        self.disable()

    # ---------- MAP LOAD ----------
    def load_map(self, map_name):
        self.map_name = map_name
        self.clear()

        if map_name and os.path.exists(f'maps/{map_name}'):
            with open(f'maps/{map_name}', 'r') as f:
                data = json.load(f)

            for obj in data:
                self.create_object(
                    obj['type'],
                    obj['texture'],
                    Vec3(obj['x'], obj['y'], obj['z'])
                )

    # ---------- OBJECT CREATE ----------
    def create_object(self, obj_type, pos):

        if obj_type == 'wall':
            tex = Materials.wall
            e = Entity(model='cube', scale=(2,3,0.5), position=pos,
                       texture=tex, collider='box')
            e.texture_name = 'wall'

        elif obj_type == 'floor':
            tex = Materials.floor
            e = Entity(model='cube', scale=(2,0.5,2), position=pos,
                       texture=tex, collider='box')
            e.texture_name = 'floor'

        elif obj_type == 'ceiling':
            tex = Materials.ceiling
            e = Entity(model='cube', scale=(2,0.5,2), position=pos,
                       texture=tex)
            e.texture_name = 'ceiling'

        elif obj_type == 'rightwall':
            tex = Materials.metal
            e = Entity(model='cube', scale=(1.5,3,2), position=pos,
                       texture=tex, collider='box')
            e.wall_type = 'right'
            e.texture_name = 'metal'

        elif obj_type == 'leftwall':
            tex = Materials.metal
            e = Entity(model='cube', scale=(1.5,3,2), position=pos,
                       texture=tex, collider='box')
            e.wall_type = 'left'
            e.texture_name = 'metal'

        elif obj_type == 'lever':
            e = Entity(model='cube', scale=(0.5,1,0.5), position=pos,
                       color=color.red, collider='box')
            e.texture_name = 'none'

        e.name = obj_type
        self.objects.append(e)
        e.highlight_color = color.yellow
        e.highlight_scale = 1.05


    # ---------- CLEAR ----------
    def clear(self):
        for o in self.objects:
            destroy(o)
        self.objects = []

    # ---------- SAVE ----------
    def save_map(self):
        data = []

        for obj in self.objects:
            data.append({
                'x': obj.x,
                'y': obj.y,
                'z': obj.z,
                'type': obj.name,
                'texture': getattr(obj, 'texture_name', 'wall')
            })

        if not self.map_name:
            self.map_name = "new_map.json"

        with open(f'maps/{self.map_name}', 'w') as f:
            json.dump(data, f, indent=4)

        print("Map saved:", self.map_name)

    # ---------- INPUT ----------
    def input(self, key):

        # Tool select
        if key == '1':
            self.current_tool = 'wall'
        if key == '2':
            self.current_tool = 'floor'
        if key == '3':
            self.current_tool = 'ceiling'
        if key == '4':
            self.current_tool = 'rightwall'
        if key == '5':
            self.current_tool = 'leftwall'
        if key == '6':
            self.current_tool = 'lever'

        # Place object
        if key == 'left mouse down':
            hit = mouse.hovered_entity
        
            if hit and hit != self.ground:
                normal = mouse.normal
                pos = hit.position + normal * 2
                pos = snap(pos)
            else:
                pos = snap(mouse.world_point)
        
            self.create_object(self.current_tool, pos)

        # Save
        if key == 'f':
            self.save_map()
