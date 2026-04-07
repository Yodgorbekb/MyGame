from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import json

class SlidingWall(Entity):
    def __init__(self, position, wall_type):

        position = Vec3(position)   # <<< MUHIM TUZATISH

        super().__init__(
            model='cube',
            scale=(1,3,2),
            position=position,
            collider='box',
            color=color.azure
        )

        self.wall_type = wall_type
        self.closed_pos = Vec3(position)
        self.opened = False

        if self.wall_type == 'left':
            self.open_pos = self.closed_pos + Vec3(-2, 0, 0)
        else:
            self.open_pos = self.closed_pos + Vec3(2, 0, 0)

    def toggle(self):
        if not self.opened:
            self.animate_position(self.open_pos, duration=1)
            self.opened = True
        else:
            self.animate_position(self.closed_pos, duration=1)
            self.opened = False


class Lever(Entity):
    def __init__(self, position):
        super().__init__(
            model='cube',
            scale=(0.5,1,0.5),
            position=position,
            color=color.red,
            collider='box'
        )
        self.connected_walls = []

    def connect(self, walls):
        for w in walls:
            if distance(self.position, w.position) < 4:
                self.connected_walls.append(w)

    def activate(self):
        for w in self.connected_walls:
            w.open()


class Game(Entity):
    def __init__(self):
        super().__init__()
        self.player = FirstPersonController()
        self.player.disable()

        self.map_objects = []
        self.walls = []
        self.levers = []

    def load_map(self, map_name):
        self.clear()

        with open(f'maps/{map_name}', 'r') as f:
            data = json.load(f)

        for obj in data:
            pos = (obj['x'], obj['y'], obj['z'])
            t = obj['type']

            if t == 'wall':
                e = Entity(model='cube', scale=(2,3,0.5), position=pos, collider='box')
                self.map_objects.append(e)

            elif t == 'floor':
                e = Entity(model='cube', scale=(2,0.5,2), position=pos, collider='box')
                self.map_objects.append(e)

            elif t == 'ceiling':
                e = Entity(model='cube', scale=(2,0.5,2), position=pos)
                self.map_objects.append(e)

            elif t == 'rightwall':
                w = SlidingWall(pos, 'right')
                self.walls.append(w)

            elif t == 'leftwall':
                w = SlidingWall(pos, 'left')
                self.walls.append(w)

            elif t == 'lever':
                l = Lever(pos)
                self.levers.append(l)

        # Leverlarni devorlar bilan bog‘lash
        for l in self.levers:
            l.connect(self.walls)

        self.player.enable()
        self.player.position = (0,2,0)

    def clear(self):
        for o in self.map_objects:
            destroy(o)
        for w in self.walls:
            destroy(w)
        for l in self.levers:
            destroy(l)

        self.map_objects = []
        self.walls = []
        self.levers = []

    def input(self, key):
        if key == 'e':
            for l in self.levers:
                if distance(self.player.position, l.position) < 2:
                    l.activate()
