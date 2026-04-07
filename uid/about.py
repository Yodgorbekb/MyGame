from ursina import *

class About(Entity):
    def __init__(self):
        super().__init__(parent=camera.ui)

        self.bg = Entity(parent=self, model='quad', scale=(2,1), color=color.gray)

        self.title = Text("About Game", y=0.4, scale=2, parent=self)

        self.text = Text(
            text=
            "Bu o'yin anomaly topish haqida.\n"
            "Dasturchi: Your Name\n"
            "Email: example@mail.com\n"
            "Telegram: @username\n"
            "GitHub: github.com/username\n",
            y=0.1,
            origin=(0,0),
            wordwrap=40,
            parent=self
        )