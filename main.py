import arcade
from arcade.gui import UIFlatButton, UIAnchorLayout

# Размеры окна
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Невероятный шутан"

arcade.load_font("resources/fonts/Metroplex Shadow.ttf")
button_style = {
    "normal": UIFlatButton.UIStyle(
        font_name = ("Metroplex Shadow", 'arial'),
        font_size = 18,
        font_color = arcade.color.BLACK,
        bg = (38, 70, 83, 255),
        border = (42, 157, 143, 255),
        border_width = 2,
    ),
    "hover": UIFlatButton.UIStyle(
        font_name = ("Metroplex Shadow", 'arial'),
        font_size = 18,
        font_color = arcade.color.WHITE,
        bg = (38, 70, 83, 255),
        border = (42, 157, 143, 255),
        border_width = 2,
    ),
    "press": UIFlatButton.UIStyle(
        font_name = ("Metroplex Shadow", 'arial'),
        font_size = 18,
        font_color = arcade.color.BLUE_SAPPHIRE,
        bg = (38, 70, 83, 255),
        border = (42, 157, 143, 255),
        border_width = 2,
    ),
    "disabled": UIFlatButton.UIStyle(
        font_name = ("Metroplex Shadow", 'arial'),
        font_size = 18,
        font_color = arcade.color.GRAY,
        bg = (38, 70, 83, 255),
        border = (42, 157, 143, 255),
        border_width = 2,
    ),
}


class Shutan(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        arcade.set_background_color(arcade.color.BLACK)
        self.ui = arcade.gui.UIManager()
        self.ui.enable()
        start_button = arcade.gui.UIFlatButton(text="Start", width=200, style=button_style)
        anchor = UIAnchorLayout()
        anchor.add(start_button)
        self.ui.add(anchor)

    def setup(self):
        pass
    def on_draw(self):
        """Этот метод отвечает за отрисовку содержимого окна"""
        self.clear()
        self.ui.draw()


    def on_update(self, delta_time):
        """Этот метод отвечает за обновление логики игры (анимации, взаимодействия и т. д.)"""
        pass
class MenuView(arcade.View):
    def  __init__(self, window: Shutan):
        super().__init__(window)
        self.manager = arcade.gui.UIManager()
        start_button = arcade.gui.UIFlatButton(text="Начать игру", width=200, style=button_style)
        settings_button = arcade.gui.UIFlatButton(text="Настройки", width=200, style=button_style)
        exit_button = arcade.gui.UIFlatButton(text="Выход", width=200, style=button_style)

def main():
    game = Shutan(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    game.setup()
    arcade.run()


if __name__ == "__main__":
    main()