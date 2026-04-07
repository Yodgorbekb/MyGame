from ursina import *

class World:
    def __init__(self):
        self.ground = Entity(
            model='plane',
            scale=20,
            texture='white_cube',
            texture_scale=(20,20),
            collider='box'
        )

        self.table = Entity(
            model='cube',
            color=color.brown,
            scale=(2,1,2),
            position=(0,0.5,3),
            collider='box'
        )
