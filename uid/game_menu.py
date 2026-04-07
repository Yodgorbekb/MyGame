from ursina import *
import os

class GameMenu(Entity):
    def __init__(self):
        super().__init__(parent=camera.ui)
        self.start_game = None

        self.bg = Entity(parent=self, model='quad', scale=(2,1), color=color.gray)
        self.title = Text("Select Map", y=0.3, scale=2, parent=self)

        self.buttons = []
        self.load_maps()

    def load_maps(self):
        maps = os.listdir('maps')

        y = 0.1
        for m in maps:
            b = Button(text=m, y=y, scale=(0.4,0.08), parent=self)

            def click_func(map_name=m):
                if self.start_game:
                    self.start_game(map_name)

            b.on_click = click_func
            self.buttons.append(b)
            y -= 0.1
