from ursina import *

class MainMenu(Entity):
    def __init__(self):
        super().__init__(parent=camera.ui)

        self.bg = Entity(parent=self, model='quad', scale=(2,1), color=color.dark_gray)

        self.title = Text("My Horror Game", y=0.3, scale=2, parent=self)

        self.game_button = Button(text="Game Mode", y=0.1, scale=(0.3,0.1), parent=self)
        self.editor_button = Button(text="Editor Mode", y=-0.05, scale=(0.3,0.1), parent=self)
        self.about = Button(text='About', y=-0.2, scale=(0.3,0.1), parent=self)
        self.quit_button = Button(text="Quit", y=-0.4, scale=(0.3,0.1), parent=self)

        self.quit_button.on_click = application.quit
        
