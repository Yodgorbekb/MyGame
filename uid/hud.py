from ursina import *

class PickupText(Text):
    def __init__(self):
        super().__init__(
            text='E',
            origin=(0,0),
            scale=2,
            enabled=False
        )

    def enable(self):
        self.enabled = True

    def disable(self):
        self.enabled = False
