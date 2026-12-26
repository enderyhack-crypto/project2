import arcade
import pyglet
from arcade.gui import UIFlatButton, UIAnchorLayout, UIBoxLayout, UILabel
from pathlib import Path
from pyglet.font.ttf import TruetypeInfo

#Константы
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Невероятный шутан"
MAIN_MENU_START_TEXT = "start"
MAIN_MENU_SETTINGS_TEXT = "settings"
MAIN_MENU_EXIT_TEXT = "exit"
MAIN_MENU_TEXT = "NEVEROYATNY\nSHUTAN"
MAIN_MENU_TEXT_FONT = "Guardian Pro"
MAIN_MENU_TEXT_FONT_SIZE = 48
MAIN_MENU_TEXT_COLOR = arcade.color.WHITE
BUTTON_STYLE_FONT = "Guardian Pro"
BUTTON_STYLE_FONT_SIZE = 20

#Не константы
main_bg_sound_volume = 0.5

#Удобная штука для нахождения Family Name кастомных шрифтов
for ttf_path in sorted(Path("resources/fonts").glob("*.ttf")):
    arcade.load_font(ttf_path)
print("Pyglet увидел шрифты:", pyglet.font.get_custom_font_names())

#подгрузка ресурсов
menu_bg_sound = arcade.load_sound("resources/sounds/MENU_SOUND.mp3")
menu_hover_sound = arcade.load_sound("resources/sounds/MENU_BUTTON_HOVER_SOUND.wav")
menu_click_sound = arcade.load_sound("resources/sounds/MENU_BUTTON_CLICK_SOUND.wav")
button_style = {
    "normal": UIFlatButton.UIStyle(
        font_name=(BUTTON_STYLE_FONT, "arial"),
        font_size=BUTTON_STYLE_FONT_SIZE,
        font_color=arcade.color.BLACK,
        bg=(169, 170, 174, 255),
        border=(56, 62, 66, 255),
        border_width=5,
    ),
    "hover": UIFlatButton.UIStyle(
        font_name=(BUTTON_STYLE_FONT, "arial"),
        font_size=BUTTON_STYLE_FONT_SIZE + 2,
        font_color=arcade.color.WHITE,
        bg=(169, 170, 174, 255),
        border=(42, 157, 143, 255),
        border_width=5,
    ),
    "press": UIFlatButton.UIStyle(
        font_name=(BUTTON_STYLE_FONT, "arial"),
        font_size=BUTTON_STYLE_FONT_SIZE,
        font_color=arcade.color.BLACK,
        bg=(169, 170, 174, 255),
        border=(42, 157, 143, 255),
        border_width=5,
    ),
    "disabled": UIFlatButton.UIStyle(
        font_name=(BUTTON_STYLE_FONT, "arial"),
        font_size=BUTTON_STYLE_FONT_SIZE,
        font_color=arcade.color.GRAY,
        bg=(169, 170, 174, 255),
        border=(56, 62, 66, 255),
        border_width=5,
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

        self.ui = arcade.gui.UIManager()
        self.music_player = None
        start_button = UIFlatButton(text=MAIN_MENU_START_TEXT, width=200, style=button_style)
        settings_button = UIFlatButton(text=MAIN_MENU_SETTINGS_TEXT, width=200, style=button_style)
        exit_button = UIFlatButton(text=MAIN_MENU_EXIT_TEXT, width=200, style=button_style)
        self.buttons = [start_button, settings_button, exit_button]
        self._was_hovered = {btn: False for btn in self.buttons}
        self._was_pressed = {btn: False for btn in self.buttons}
        self.sound_delay = 0.25
        self.time_since_last_sound = 0.25


        start_button.on_click = self.on_click_start
        settings_button.on_click = self.on_click_settings
        exit_button.on_click = self.on_click_exit

        title_label = UILabel(
            text = MAIN_MENU_TEXT,
            font_name = (MAIN_MENU_TEXT_FONT, "arial"),
            font_size = MAIN_MENU_TEXT_FONT_SIZE,
            text_color = MAIN_MENU_TEXT_COLOR,
            multiline=True,
        ).with_padding(bottom=25)

        self.v_box = UIBoxLayout(align="left", space_between=20)
        self.v_box.add(title_label)
        self.v_box.add(start_button)
        self.v_box.add(settings_button)
        self.v_box.add(exit_button)

        anchor = self.ui.add(UIAnchorLayout())
        anchor.add(
            child=self.v_box,
            anchor_x="left",
            anchor_y="top",
            align_y = -50,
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
        if self.music_player is None:
            self.music_player = arcade.play_sound(
                menu_bg_sound,
                volume=main_bg_sound_volume,
                loop=True,
            )

    def on_hide_view(self):
        self.ui.disable()
        if self.music_player is not None:
            arcade.stop_sound(self.music_player)
            self.music_player = None
    def on_update(self, delta_time:float):
        self.time_since_last_sound = self.time_since_last_sound + delta_time
        for btn in self.buttons:
            is_hovered = btn.hovered
            is_pressed = btn.pressed
            if is_hovered and not self._was_hovered[btn] and not btn.disabled:
                if self.time_since_last_sound >= self.sound_delay:
                    arcade.play_sound(menu_hover_sound, volume=0.2)
                    self.time_since_last_sound = 0.0
            if is_pressed and not self._was_pressed[btn] and self._was_hovered[btn] and not btn.disabled:
                if self.time_since_last_sound >= self.sound_delay:
                    arcade.play_sound(menu_click_sound, volume=0.2)
                    self.time_since_last_sound = 0.0
            self._was_hovered[btn] = is_hovered
            self._was_pressed[btn] = is_pressed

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
        arcade.set_background_color(arcade.color.DARK_BYZANTIUM)

    def on_draw(self):
        self.clear()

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