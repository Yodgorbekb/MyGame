from ursina import *

class Ball(Entity):
    def __init__(self, position=(0,2,0)):
        super().__init__(
            model='sphere',
            color=color.red,
            scale=0.5,
            position=position,
            collider='box'
        )

        self.held = False

    def check_player_distance(self, player, text):
        if self.held:
            self.position = player.position + Vec3(0,1,1)
            text.disable()
            return

        dist = distance(player.position, self.position)

        if dist < 2:
            text.enable()
        else:
            text.disable()

    def toggle_pickup(self, player):
        dist = distance(player.position, self.position)

        if dist < 2 and not self.held:
            self.held = True
            self.parent = player
            self.position = Vec3(0,1,2)

        elif self.held:
            self.held = False
            self.parent = scene
