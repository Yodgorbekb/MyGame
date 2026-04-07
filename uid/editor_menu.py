from ursina import *
import os

class EditorMenu(Entity):
    def __init__(self):
        super().__init__(parent=camera.ui)
        self.start_editor = None

        self.bg = Entity(parent=self, model='quad', scale=(2,1), color=color.gray)
        self.title = Text("Editor Maps", y=0.3, scale=2, parent=self)

        self.new_button = Button(text="New World", y=0.2, scale=(0.4,0.08), parent=self)

        def new_world():
            if self.start_editor:
                self.start_editor(None)

        self.new_button.on_click = new_world

        self.buttons = []
        self.load_maps()

    def load_maps(self):
        maps = os.listdir('maps')

        y = 0.05
        for m in maps:
            b = Button(text=m, y=y, scale=(0.4,0.08), parent=self)

            def click_func(map_name=m):
                if self.start_editor:
                    self.start_editor(map_name)

            b.on_click = click_func
            self.buttons.append(b)
            y -= 0.1
