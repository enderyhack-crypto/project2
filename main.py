import arcade
from arcade.gui import UIFlatButton, UIAnchorLayout, UIBoxLayout

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Невероятный шутан"

arcade.load_font("resources/fonts/Metroplex Shadow.ttf")

button_style = {
    "normal": UIFlatButton.UIStyle(
        font_name=("Metroplex Shadow", "arial"),
        font_size=30,
        font_color=arcade.color.BLACK,
        bg=(169, 170, 174, 255),
        border=(56, 62, 66, 255),
        border_width=3,
    ),
    "hover": UIFlatButton.UIStyle(
        font_name=("Metroplex Shadow", "arial"),
        font_size=31,
        font_color=arcade.color.WHITE,
        bg=(169, 170, 174, 255),
        border=(42, 157, 143, 255),
        border_width=3,
    ),
    "press": UIFlatButton.UIStyle(
        font_name=("Metroplex Shadow", "arial"),
        font_size=30,
        font_color=arcade.color.BLACK,
        bg=(169, 170, 174, 255),
        border=(42, 157, 143, 255),
        border_width=3,
    ),
    "disabled": UIFlatButton.UIStyle(
        font_name=("Metroplex Shadow", "arial"),
        font_size=30,
        font_color=arcade.color.GRAY,
        bg=(169, 170, 174, 255),
        border=(42, 157, 143, 255),
        border_width=3,
    ),
}


class Shutan(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        arcade.set_background_color(arcade.color.BLACK)


class MenuView(arcade.View):
    def __init__(self, window: Shutan):
        super().__init__(window)
        self.window_ref = window

        # Один менеджер UI на этот View
        self.ui = arcade.gui.UIManager()

        start_button = UIFlatButton(text="Начать игру", width=200, style=button_style)
        settings_button = UIFlatButton(text="Настройки", width=200, style=button_style)
        exit_button = UIFlatButton(text="Выход", width=200, style=button_style)

        start_button.on_click = self.on_click_start
        settings_button.on_click = self.on_click_settings
        exit_button.on_click = self.on_click_exit

        self.v_box = UIBoxLayout(space_between=20)
        self.v_box.add(start_button)
        self.v_box.add(settings_button)
        self.v_box.add(exit_button)

        self.ui.add(
            UIAnchorLayout(
                anchor_x="center_x",
                anchor_y="center_y",
                child=self.v_box,
            )
        )

    def on_click_start(self, event):
        game_view = GameView(self.window_ref)
        game_view.setup()
        self.window_ref.show_view(game_view)

    def on_click_settings(self, event):
        pass

    def on_click_exit(self, event):
        arcade.exit()

    def on_show_view(self):
        arcade.set_background_color(arcade.color.BLACK)
        self.ui.enable()

    def on_hide_view(self):
        self.ui.disable()

    def on_draw(self):
        self.clear()
        self.ui.draw()


class GameView(arcade.View):
    def __init__(self, window: Shutan):
        super().__init__(window)
        self.window_ref = window

    def setup(self):
        pass

    def on_show_view(self):
        arcade.set_background_color(arcade.color.AMAZON)

    def on_draw(self):
        self.clear()
        arcade.draw_text(
            "Игровая сцена", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2,
            arcade.color.WHITE, 40, anchor_x="center"
        )

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ESCAPE:
            menu_view = MenuView(self.window_ref)
            self.window_ref.show_view(menu_view)


def main():
    game = Shutan(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    menu_view = MenuView(game)
    game.show_view(menu_view)
    arcade.run()


if __name__ == "__main__":
    main()