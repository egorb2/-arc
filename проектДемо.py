import arcade

SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 650
SCREEN_TITLE = "Платформер:3Ур"

CHARACTER_SCALING = 1.0
TILE_SCALING = 0.5
SPRITE_PIXEL_SIZE = 128
GRID_PIXEL_SIZE = SPRITE_PIXEL_SIZE * TILE_SCALING

PLAYER_MOVEMENT_SPEED = 5
GRAVITY = 1.0
PLAYER_JUMP_SPEED = 20


class MenuView(arcade.View):
    """ Главное меню (Начальный экран) """

    def on_show_view(self):
        self.window.background_color = arcade.color.DARK_BLUE_GRAY

    def on_draw(self):
        self.clear()
        arcade.draw_text("МОЯ ИГРА", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 50,
                         arcade.color.WHITE, font_size=50, anchor_x="center")
        arcade.draw_text("Нажмите Enter, чтобы начать", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 - 20,
                         arcade.color.WHITE, font_size=20, anchor_x="center")
        arcade.draw_text("Управление: Стрелки или WASD", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 - 50,
                         arcade.color.GRAY, font_size=15, anchor_x="center")

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ENTER:
            game_view = GameView()
            game_view.setup(level=1)
            self.window.show_view(game_view)


class GameOverView(arcade.View):
    """ Экран проигрыша """

    def on_show_view(self):
        self.window.background_color = arcade.color.BLACK

    def on_draw(self):
        self.clear()
        arcade.draw_text("ИГРА ОКОНЧЕНА", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2,
                         arcade.color.RED, 50, anchor_x="center")
        arcade.draw_text("Нажмите Enter для рестарта", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 - 50,
                         arcade.color.WHITE, 20, anchor_x="center")

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ENTER:
            menu_view = MenuView()
            self.window.show_view(menu_view)


class VictoryView(arcade.View):
    """ Экран победы """

    def on_show_view(self):
        self.window.background_color = arcade.color.DARK_GREEN

    def on_draw(self):
        self.clear()
        arcade.draw_text("ПОБЕДА!", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2,
                         arcade.color.GOLD, 50, anchor_x="center")
        arcade.draw_text("Вы прошли все уровни!", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 - 50,
                         arcade.color.WHITE, 20, anchor_x="center")
        arcade.draw_text("Нажмите Enter, чтобы выйти в меню", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 - 80,
                         arcade.color.LIGHT_GRAY, 15, anchor_x="center")

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ENTER:
            menu_view = MenuView()
            self.window.show_view(menu_view)


class GameView(arcade.View):
    """ Основной класс игры """

    def __init__(self):
        super().__init__()

        self.scene = None
        self.player_sprite = None
        self.physics_engine = None
        self.camera = None
        self.gui_camera = None

        self.level = 1
        self.max_levels = 3

        self.collect_sound = arcade.load_sound(":resources:sounds/coin1.wav")
        self.jump_sound = arcade.load_sound(":resources:sounds/jump1.wav")
        self.game_over_sound = arcade.load_sound(":resources:sounds/gameover1.wav")

    def setup(self, level):
        self.level = level

        self.camera = arcade.Camera2D()
        self.gui_camera = arcade.Camera2D()

        self.scene = arcade.Scene()
        self.create_level_geometry(level)

        image_source = ":resources:images/animated_characters/female_adventurer/femaleAdventurer_idle.png"
        self.player_sprite = arcade.Sprite(image_source, CHARACTER_SCALING)
        self.player_sprite.center_x = 64
        self.player_sprite.center_y = 128
        self.scene.add_sprite("Player", self.player_sprite)

        self.physics_engine = arcade.PhysicsEnginePlatformer(
            self.player_sprite,
            gravity_constant=GRAVITY,
            walls=self.scene["Walls"]
        )

        if level == 1:
            self.window.background_color = arcade.color.AMAZON
        elif level == 2:
            self.window.background_color = arcade.color.SLATE_GRAY
        else:
            self.window.background_color = arcade.color.MIDNIGHT_BLUE

    def create_level_geometry(self, level):
        self.scene.add_sprite_list("Walls", use_spatial_hash=True)
        self.scene.add_sprite_list("Goal", use_spatial_hash=True)

        ground_img = ":resources:images/tiles/grassMid.png"
        box_img = ":resources:images/tiles/boxCrate_double.png"
        flag_img = ":resources:images/items/flagGreen1.png"

        if level == 1:
            for x in range(0, 1250, 64):
                wall = arcade.Sprite(ground_img, TILE_SCALING)
                wall.center_x = x
                wall.center_y = 32
                self.scene.add_sprite("Walls", wall)

            coordinate_list = [[512, 96], [700, 96], [764, 96], [764, 160]]
            for coordinate in coordinate_list:
                wall = arcade.Sprite(box_img, TILE_SCALING)
                wall.position = coordinate
                self.scene.add_sprite("Walls", wall)

            goal = arcade.Sprite(flag_img, TILE_SCALING)
            goal.position = [1100, 96]
            self.scene.add_sprite("Goal", goal)

        elif level == 3:
            for x in range(0, 2000, 64):
                if 300 < x < 500 or 800 < x < 1000:
                    continue
                wall = arcade.Sprite(ground_img, TILE_SCALING)
                wall.center_x = x
                wall.center_y = 32
                self.scene.add_sprite("Walls", wall)

            platforms = [[400, 200], [900, 200], [1200, 150]]
            for p in platforms:
                wall = arcade.Sprite(box_img, TILE_SCALING)
                wall.position = p
                self.scene.add_sprite("Walls", wall)

            goal = arcade.Sprite(flag_img, TILE_SCALING)
            goal.position = [1800, 96]
            self.scene.add_sprite("Goal", goal)

        elif level == 2:
            for x in range(0, 500, 64):
                wall = arcade.Sprite(ground_img, TILE_SCALING)
                wall.center_x = x
                wall.center_y = 32
                self.scene.add_sprite("Walls", wall)

            for i in range(10):
                wall = arcade.Sprite(box_img, TILE_SCALING)
                wall.center_x = 400 + (i * 100)
                wall.center_y = 100 + (i * 70)
                self.scene.add_sprite("Walls", wall)

            final_x = 400 + (9 * 100) + 150
            final_y = 100 + (9 * 70)
            wall = arcade.Sprite(ground_img, TILE_SCALING)
            wall.center_x = final_x
            wall.center_y = final_y
            self.scene.add_sprite("Walls", wall)

            goal = arcade.Sprite(flag_img, TILE_SCALING)
            goal.position = [final_x, final_y + 64]
            self.scene.add_sprite("Goal", goal)

    def on_draw(self):
        self.clear()

        self.camera.use()
        self.scene.draw()

        self.gui_camera.use()
        arcade.draw_text(f"Уровень: {self.level}", 10, SCREEN_HEIGHT - 30, arcade.color.WHITE, 14)

    def on_key_press(self, key, modifiers):
        if key == arcade.key.UP or key == arcade.key.W:
            if self.physics_engine.can_jump():
                self.player_sprite.change_y = PLAYER_JUMP_SPEED
                arcade.play_sound(self.jump_sound)
        elif key == arcade.key.LEFT or key == arcade.key.A:
            self.player_sprite.change_x = -PLAYER_MOVEMENT_SPEED
        elif key == arcade.key.RIGHT or key == arcade.key.D:
            self.player_sprite.change_x = PLAYER_MOVEMENT_SPEED

    def on_key_release(self, key, modifiers):
        if key == arcade.key.LEFT or key == arcade.key.A:
            self.player_sprite.change_x = 0
        elif key == arcade.key.RIGHT or key == arcade.key.D:
            self.player_sprite.change_x = 0

    def center_camera_to_player(self):
        self.camera.position = self.player_sprite.position

    def on_update(self, delta_time):
        self.physics_engine.update()
        self.center_camera_to_player()

        if self.player_sprite.center_y < -100:
            arcade.play_sound(self.game_over_sound)
            view = GameOverView()
            self.window.show_view(view)

        if arcade.check_for_collision_with_list(self.player_sprite, self.scene["Goal"]):
            arcade.play_sound(self.collect_sound)
            if self.level < self.max_levels:
                self.setup(self.level + 1)
            else:
                view = VictoryView()
                self.window.show_view(view)


def main():
    window = arcade.Window(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    start_view = MenuView()
    window.show_view(start_view)
    arcade.run()


if __name__ == "__main__":
    main()
