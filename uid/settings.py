from ursina import *

class SettingsMenu(Entity):
    def __init__(self):
        super().__init__(parent=camera.ui)

        self.bg = Entity(
            parent=self,
            model='quad',
            scale=(1,0.6),
            color=color.gray
        )

        self.title = Text("Settings", parent=self, y=0.2)

        self.sens_text = Text("Mouse Sensitivity", parent=self, y=0.05)

        self.slider = Slider(
            min=0.5,
            max=5,
            default=2,
            step=0.1,
            parent=self,
            y=-0.05,
            scale=0.5
        )

        self.back_button = Button(
            text="Back",
            parent=self,
            y=-0.2,
            scale=(0.3,0.1)
        )
