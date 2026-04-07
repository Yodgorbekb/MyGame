from ursina import *
from uid.menu import MainMenu
from uid.game_menu import GameMenu
from uid.editor_menu import EditorMenu
from uid.about import About
from game import Game
from editor import Editor
from settings_manager import load_settings

app = Ursina()

main_menu = MainMenu()
game_menu = GameMenu()
editor_menu = EditorMenu()
about = About()

game = Game()
editor = Editor()

game.disable()
editor.disable()
game_menu.disable()
editor_menu.disable()
about.disable()

def open_game_menu():
    main_menu.disable()
    game_menu.enable()

def open_editor_menu():
    main_menu.disable()
    editor_menu.enable()

def open_about():
    main_menu.disable()
    about.enable()

def start_game(map_name):
    game_menu.disable()
    game.load_map(map_name)
    game.enable()
    mouse.locked = True
    mouse.visible = False

def start_editor(map_name=None):
    editor_menu.disable()
    editor.load_map(map_name)
    editor.enable()
    mouse.locked = False
    mouse.visible = True
    
settings = load_settings()
sky = Sky(texture=f"assets/skybox/{settings['skybox']}")
AmbientLight(color=color.rgba(100,100,100,0.3))
DirectionalLight(y=2, z=3)

main_menu.game_button.on_click = open_game_menu
main_menu.editor_button.on_click = open_editor_menu


game_menu.start_game = start_game
editor_menu.start_editor = start_editor

app.run()
