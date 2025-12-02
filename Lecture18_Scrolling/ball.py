from pico2d import *
import game_world
import game_framework
import random
import common

class Ball:
    image = None

    def __init__(self, x = None, y = None, dir = 1):
        if Ball.image == None:
            Ball.image = load_image('ball21x21.png')
        self.x = x if x else random.randint(100, common.court.w - 100)
        self.y = y if y else random.randint(100, common.court.h - 100)

        # self.collision_width = 10
        # self.collision_height = 10

    def draw(self):
        # sx = self.x - common.court.window_left
        # sy = self.y - common.court.window_bottom
        # self.image.clip_draw(0, 0, Ball.image.w, Ball.image.h, sx, sy)
        #
        # Temp_Left, Temp_Bottom, Temp_Right, Temp_Top = self.get_bb()
        # Left = Temp_Left - common.court.window_left
        # Bottom = Temp_Bottom - common.court.window_bottom
        # Right = Temp_Right - common.court.window_left
        # Top = Temp_Top - common.court.window_bottom
        #
        # draw_rectangle(Left, Bottom, Right, Top)
        pass

    def update(self):
        pass

    def get_bb(self):
        # return (self.x - self.collision_width, self.y - self.collision_height,
        #         self.x + self.collision_width, self.y + self.collision_height)
        return None

    def handle_collision(self, group, other):
        match group:
            case 'boy:ball':
                game_world.remove_object(self)
            case 'zombie:ball':
                game_world.remove_object(self)