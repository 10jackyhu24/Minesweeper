import pygame
import numpy
import random
import time

class Minesweeper:
    def __init__(self) -> None:
        pygame.init()
        self.COLLOR = {
            'LIGHT_WHITE': (255, 255, 255),
            'WHITE': (150, 150, 150),
            'LIGHT_GRAY': (60, 60, 60),
            'DARK_GRAY': (30, 30, 30),
            'BLACK': (10, 10, 10),
            'BROWN': (189, 94, 0),
            'ORANGE': (255, 209, 163),
            'RED': (150, 50, 50)
        }
        self.events = {
            'quit': False,
            'is_left_key_down': False,
            'is_right_key_down': False,
            'is_game_over': False
        }
        self.game_width = 10
        self.game_height = 10

    def start(self):
        while True:
            self.setting_window_display()
            if self.events['quit']:
                break
            self.game_window_display(self.game_width, self.game_height)
            if self.events['quit']:
                break
        pygame.quit()

    def setting_window_display(self):
        SETTING_WIN_SIZE = (400, 500)
        BUTTON_SIZE = (350, 70)
        START_BUTTON_Y_POS = 300
        QUIT_BUTTON_Y_POS = 400
        setting_screen = pygame.display.set_mode(SETTING_WIN_SIZE)
        setting_slider_x = {
            'width': 30 + 17.5 * (self.game_width - 10),
            'height': 30 + 17.5 * (self.game_height - 10)
        }
        pygame.display.set_caption("Minesweeper Setting")
        while True:
            self.event_detect()
            if self.events['quit']:
                return
            
            setting_screen.fill(self.COLLOR['DARK_GRAY'])

            # Width
            self.draw_text_on_obj(f'Width: {self.game_width}', 42, setting_screen, (0, 20), (SETTING_WIN_SIZE[0], 20), self.COLLOR['WHITE'])
            self.draw_slider(setting_screen, self.COLLOR['WHITE'], (20, 60), (SETTING_WIN_SIZE[0] - 2 * 20, 10), self.COLLOR['LIGHT_WHITE'], setting_slider_x['width'])
            if self.is_mouse_on_obj((20, 60), (SETTING_WIN_SIZE[0] - 2 * 20, 10)) and self.events['is_left_key_down']:
                setting_slider_x['width'] = pygame.mouse.get_pos()[0]
                self.game_width = int((setting_slider_x['width'] - 20) / (SETTING_WIN_SIZE[0] - 2 * 20) * 20) + 10

            # Height
            self.draw_text_on_obj(f'Height: {self.game_height}', 42, setting_screen, (0, 100), (SETTING_WIN_SIZE[0], 20), self.COLLOR['WHITE'])
            self.draw_slider(setting_screen, self.COLLOR['WHITE'], (20, 140), (SETTING_WIN_SIZE[0] - 2 * 20, 10), self.COLLOR['LIGHT_WHITE'], setting_slider_x['height'])
            if self.is_mouse_on_obj((20, 140), (SETTING_WIN_SIZE[0] - 2 * 20, 10)) and self.events['is_left_key_down']:
                setting_slider_x['height'] = pygame.mouse.get_pos()[0]
                self.game_height = int((setting_slider_x['height'] - 20) / (SETTING_WIN_SIZE[0] - 2 * 20) * 20) + 10

            # Start game button
            if self.is_mouse_on_obj(((SETTING_WIN_SIZE[0] - BUTTON_SIZE[0]) // 2, START_BUTTON_Y_POS), BUTTON_SIZE):
                pygame.draw.rect(setting_screen, self.COLLOR['WHITE'], ((SETTING_WIN_SIZE[0] - BUTTON_SIZE[0]) // 2, START_BUTTON_Y_POS, BUTTON_SIZE[0], BUTTON_SIZE[1]))
                self.draw_text_on_obj('Start game', 48, setting_screen, ((SETTING_WIN_SIZE[0] - BUTTON_SIZE[0]) // 2, START_BUTTON_Y_POS), BUTTON_SIZE, self.COLLOR['BLACK'])
                if self.events['is_left_key_down']:
                    self.events['is_left_key_down'] = False
                    return
            else:
                pygame.draw.rect(setting_screen, self.COLLOR['LIGHT_GRAY'], ((SETTING_WIN_SIZE[0] - BUTTON_SIZE[0]) // 2, START_BUTTON_Y_POS, BUTTON_SIZE[0], BUTTON_SIZE[1]))
                self.draw_text_on_obj('Start game', 48, setting_screen, ((SETTING_WIN_SIZE[0] - BUTTON_SIZE[0]) // 2, START_BUTTON_Y_POS), BUTTON_SIZE, self.COLLOR['LIGHT_WHITE'])

            # Quit game button
            if self.is_mouse_on_obj(((SETTING_WIN_SIZE[0] - BUTTON_SIZE[0]) // 2, QUIT_BUTTON_Y_POS), BUTTON_SIZE):
                pygame.draw.rect(setting_screen, self.COLLOR['WHITE'], ((SETTING_WIN_SIZE[0] - BUTTON_SIZE[0]) // 2, QUIT_BUTTON_Y_POS, BUTTON_SIZE[0], BUTTON_SIZE[1]))
                self.draw_text_on_obj('Quit game', 48, setting_screen, ((SETTING_WIN_SIZE[0] - BUTTON_SIZE[0]) // 2, QUIT_BUTTON_Y_POS), BUTTON_SIZE, self.COLLOR['BLACK'])
                if self.events['is_left_key_down']:
                    self.events['quit'] = True
                    return
            else:
                pygame.draw.rect(setting_screen, self.COLLOR['LIGHT_GRAY'], ((SETTING_WIN_SIZE[0] - BUTTON_SIZE[0]) // 2, QUIT_BUTTON_Y_POS, BUTTON_SIZE[0], BUTTON_SIZE[1]))
                self.draw_text_on_obj('Quit game', 48, setting_screen, ((SETTING_WIN_SIZE[0] - BUTTON_SIZE[0]) // 2, QUIT_BUTTON_Y_POS), BUTTON_SIZE, self.COLLOR['LIGHT_WHITE'])
                
            pygame.display.flip()

    def game_window_display(self, game_width, game_height):
        GAME_WIN_SIZE = (3 + game_width * (28 + 3) + 300, 3 + game_height * (28 + 3))
        self.game_screen = pygame.display.set_mode(GAME_WIN_SIZE)
        pygame.display.set_caption("Minesweeper Game")
        self.events['is_game_over'] = False

        # game_arr -1 is bomb
        self.game_arr = numpy.zeros((game_height, game_width))

        # game_flag -1 is open, 0 is not open, 1 is flag, 2 is ?
        self.game_flag = numpy.zeros((game_height, game_width))
        
        num_of_bombs = random.randint(int(game_width * game_height * 0.1), int(game_width * game_height * 0.2))
        # num_of_bombs = 10
        first_click = True
        self.flag_count = 0
        score = 0

        for i in range(num_of_bombs):
            x = random.randint(0, game_width - 1)
            y = random.randint(0, game_height - 1)
            while self.game_arr[y][x] == -1:
                x = random.randint(0, game_width - 1)
                y = random.randint(0, game_height - 1)
            self.game_arr[y][x] = -1

        print(f'all:{num_of_bombs}')
        self.game_screen.fill(self.COLLOR['DARK_GRAY'])
        self.draw_text_on_obj('Time:', 32, self.game_screen, (28 * game_width + game_width * 3 + 3 + 10, 10), (150, 20), self.COLLOR['ORANGE'])
        self.draw_text_on_obj('00 : 00 : 00', 32, self.game_screen, (28 * game_width + game_width * 3 + 3 + 120, 10), (130, 20), self.COLLOR['LIGHT_WHITE'])
        self.draw_text_on_obj('Number of bombs: ', 32, self.game_screen, (28 * game_width + game_width * 3 + 3 + 50, 50), (150, 20), self.COLLOR['ORANGE'])
        self.draw_text_on_obj('?', 32, self.game_screen, (28 * game_width + game_width * 3 + 3 + 220, 50), (50, 20), self.COLLOR['LIGHT_WHITE'])
        self.draw_text_on_obj('Number of flag: ', 32, self.game_screen, (28 * game_width + game_width * 3 + 3 + 60, 90), (150, 20), self.COLLOR['ORANGE'])
        self.draw_text_on_obj('0', 32, self.game_screen, (28 * game_width + game_width * 3 + 3 + 220, 90), (40, 20), self.COLLOR['LIGHT_WHITE'])
        # self.draw_text_on_obj('Score: ', 32, self.game_screen, (28 * game_width + game_width * 3 + 3 + 60, 130), (150, 20), self.COLLOR['ORANGE'])
        # self.draw_text_on_obj('0', 32, self.game_screen, (28 * game_width + game_width * 3 + 3 + 180, 130), (40, 20), self.COLLOR['LIGHT_WHITE'])
        
        for i in range(self.game_height):
            for j in range(self.game_width):
                pygame.draw.rect(self.game_screen, self.COLLOR['BROWN'], ((28 * j + j * 3 + 3, 28 * i + i * 3 + 3), (28, 28)))

        while True:
            self.event_detect()
            if self.events['quit']:
                return
            for i in range(game_height):
                for j in range(game_width):                    
                    if not self.events['is_game_over'] and self.is_mouse_on_obj((28 * j + j * 3 + 3, 28 * i + i * 3 + 3), (28, 28)):
                        if self.events['is_left_key_down'] and not self.game_flag[i][j]:
                            if first_click:
                                for m in [-1, 0, 1]:
                                    for n in [-1, 0, 1]:
                                        if i + m >= 0 and i + m < game_height and j + n >= 0 and j + n <game_width:
                                            if self.game_arr[i + m][j + n] == -1:
                                                self.game_arr[i + m][j + n] = 0
                                                num_of_bombs -= 1
                                for y in range(game_height):
                                    for x in range(game_width):
                                        for m in [-1, 0, 1]:
                                            for n in [-1, 0, 1]:
                                                if 0 <= y + m < game_height and 0 <= x + n < game_width and self.game_arr[y][x] != -1 and self.game_arr[y + m][x + n] == -1:
                                                    self.game_arr[y][x] += 1

                                pygame.draw.rect(self.game_screen, self.COLLOR['DARK_GRAY'], ((28 * game_width + game_width * 3 + 3 + 220, 50), (50, 20)))
                                self.draw_text_on_obj(f'{num_of_bombs}', 32, self.game_screen, (28 * game_width + game_width * 3 + 3 + 220, 50), (50, 20), self.COLLOR['LIGHT_WHITE'])
                                self.start_time = time.time()
                                first_click = False
                            
                            if self.game_arr[i][j] == -1:
                                for y in range(game_height):
                                    for x in range(game_width):
                                        if self.game_arr[y][x] == -1:
                                            pygame.draw.rect(self.game_screen, self.COLLOR['RED'], ((28 * x + x * 3 + 3, 28 * y + y * 3 + 3), (28, 28)))
                                        if self.game_flag[y][x] == 1:
                                            if self.game_arr[y][x] == -1:
                                                self.draw_text_on_obj('^', 24, self.game_screen, (28 * x + x * 3 + 3, 28 * y + y * 3 + 3), (28, 28), (230, 230, 230))
                                            else:
                                                self.draw_text_on_obj('^', 24, self.game_screen, (28 * x + x * 3 + 3, 28 * y + y * 3 + 3), (28, 28), (50, 50, 50))
                                        if self.game_flag[y][x] == 2:
                                            if self.game_arr[y][x] == -1:
                                                self.draw_text_on_obj('?', 24, self.game_screen, (28 * x + x * 3 + 3, 28 * y + y * 3 + 3), (28, 28), (230, 230, 230))
                                            else:
                                                self.draw_text_on_obj('?', 24, self.game_screen, (28 * x + x * 3 + 3, 28 * y + y * 3 + 3), (28, 28), (50, 50, 50))
                                self.draw_text_on_obj('You Lose', 32, self.game_screen, (28 * game_width + game_width * 3 + 3 + (300 - 100) // 2, 160), (100, 20), (235, 0, 0))
                                self.events['is_game_over'] = True

                            else:
                                # score += self.game_arr[i][j]
                                pygame.draw.rect(self.game_screen, self.COLLOR['DARK_GRAY'], ((28 * game_width + game_width * 3 + 3 + 180, 130), (40, 20)))
                                # self.draw_text_on_obj(f'{int(score)}', 32, self.game_screen, (28 * game_width + game_width * 3 + 3 + 180, 130), (40, 20), self.COLLOR['LIGHT_WHITE'])
                                self.expand(j, i, game_height, game_width)

                            self.events['is_left_key_down'] = False
                        elif self.events['is_right_key_down'] and self.game_flag[i][j] != -1:
                            if self.game_flag[i][j] == 0:
                                self.game_flag[i][j] = 1
                                self.flag_count += 1
                                pygame.draw.rect(self.game_screen, self.COLLOR['LIGHT_WHITE'], ((28 * j + j * 3 + 3, 28 * i + i * 3 + 3), (28, 28)))
                                self.draw_text_on_obj('^', 24, self.game_screen, (28 * j + j * 3 + 3, 28 * i + i * 3 + 3), (28, 28), (50, 50, 50))
                                pygame.draw.rect(self.game_screen, self.COLLOR['DARK_GRAY'], ((28 * game_width + game_width * 3 + 3 + 220, 90), (40, 20)))
                                self.draw_text_on_obj(f'{self.flag_count}', 32, self.game_screen, (28 * game_width + game_width * 3 + 3 + 220, 90), (40, 20), self.COLLOR['LIGHT_WHITE'])
                                if self.flag_count == num_of_bombs:
                                    if self.isWin(num_of_bombs):
                                        self.draw_text_on_obj('You Win!!!', 32, self.game_screen, (28 * game_width + game_width * 3 + 3 + (300 - 100) // 2, 160), (100, 20), (255, 255, 148))
                                        self.events['is_game_over'] = True

                            elif self.game_flag[i][j] == 1:
                                self.game_flag[i][j] = 2
                                pygame.draw.rect(self.game_screen, self.COLLOR['LIGHT_WHITE'], ((28 * j + j * 3 + 3, 28 * i + i * 3 + 3), (28, 28)))
                                self.draw_text_on_obj('?', 24, self.game_screen, (28 * j + j * 3 + 3, 28 * i + i * 3 + 3), (28, 28), (50, 50, 50))
                            else:
                                self.game_flag[i][j] = 0
                                self.flag_count -= 1
                                pygame.draw.rect(self.game_screen, self.COLLOR['BROWN'], ((28 * j + j * 3 + 3, 28 * i + i * 3 + 3), (28, 28)))
                                pygame.draw.rect(self.game_screen, self.COLLOR['DARK_GRAY'], ((28 * game_width + game_width * 3 + 3 + 220, 90), (40, 20)))
                                self.draw_text_on_obj(f'{self.flag_count}', 32, self.game_screen, (28 * game_width + game_width * 3 + 3 + 220, 90), (40, 20), self.COLLOR['LIGHT_WHITE'])
                            self.events['is_right_key_down'] = False
            
            # time display
            if not first_click and not self.events['is_game_over']:
                pygame.draw.rect(self.game_screen, self.COLLOR['DARK_GRAY'], ((28 * game_width + game_width * 3 + 3 + 120, 10), (130, 20)))
                self.draw_text_on_obj(self.timeStr(), 32, self.game_screen, (28 * game_width + game_width * 3 + 3 + 120, 10), (130, 20), self.COLLOR['LIGHT_WHITE'])

            # back button
            if self.is_mouse_on_obj((28 * game_width + game_width * 3 + 3 + (300 - 150) // 2, 28 * game_height + game_height * 3 + 3 - 30), (150, 30)):
                pygame.draw.rect(self.game_screen, self.COLLOR['ORANGE'], ((28 * game_width + game_width * 3 + 3 + (300 - 150) // 2, 28 * game_height + game_height * 3 + 3 - 30), (150, 30)))
                self.draw_text_on_obj('Back', 36, self.game_screen, (28 * game_width + game_width * 3 + 3 + (300 - 150) // 2, 28 * game_height + game_height * 3 + 3 - 30), (150, 30), (50, 50, 50))
                if self.events['is_left_key_down']:
                    self.events['is_left_key_down'] = False
                    return
            else:
                pygame.draw.rect(self.game_screen, self.COLLOR['BROWN'], ((28 * game_width + game_width * 3 + 3 + (300 - 150) // 2, 28 * game_height + game_height * 3 + 3 - 30), (150, 30)))
                self.draw_text_on_obj('Back', 36, self.game_screen, (28 * game_width + game_width * 3 + 3 + (300 - 150) // 2, 28 * game_height + game_height * 3 + 3 - 30), (150, 30), (50, 50, 50))
            pygame.display.flip()
    
    def isWin(self, num_of_bombs):
        count = 0
        for i in range(self.game_height):
            for j in range(self.game_width):
                if self.game_flag[i][j] == 1 and self.game_arr[i][j] == -1:
                    count += 1
        if count == num_of_bombs:
            return True
        return False
    
    def expand(self, x: int, y: int, game_height, game_width):
        if self.game_arr[y][x] == -1:
            return
        
        if self.game_flag[y][x] == 1 or self.game_flag[y][x] == 2:
            self.flag_count -= 1
            pygame.draw.rect(self.game_screen, self.COLLOR['DARK_GRAY'], ((28 * game_width + game_width * 3 + 3 + 220, 90), (40, 20)))
            self.draw_text_on_obj(f'{self.flag_count}', 32, self.game_screen, (28 * game_width + game_width * 3 + 3 + 220, 90), (40, 20), self.COLLOR['LIGHT_WHITE'])

        self.game_flag[y][x] = -1
        pygame.draw.rect(self.game_screen, self.COLLOR['ORANGE'], ((28 * x + x * 3 + 3, 28 * y + y * 3 + 3), (28, 28)))
        if self.game_arr[y][x]:
            self.draw_text_on_obj(f'{int(self.game_arr[y][x])}', 24, self.game_screen, (28 * x + x * 3 + 3, 28 * y + y * 3 + 3), (28, 28), (0, 0, 255))
        
        if self.game_arr[y][x]:
            return
        
        if 0 <= y + 1 < game_height and self.game_flag[y + 1][x] != -1:
            self.expand(x, y + 1, game_height, game_width)

        if 0 <= x + 1 < game_width and 0 <= y + 1 < game_height and self.game_flag[y + 1][x + 1] != -1:
            self.expand(x + 1, y + 1, game_height, game_width)
        
        if 0 <= x + 1 < game_width and self.game_flag[y][x + 1] != -1:
            self.expand(x + 1, y, game_height, game_width)

        if 0 <= x + 1 < game_width and 0 <= y - 1 < game_height and self.game_flag[y - 1][x + 1] != -1:
            self.expand(x + 1, y - 1, game_height, game_width)

        if 0 <= y - 1 < game_height and self.game_flag[y - 1][x] != -1:
            self.expand(x, y - 1, game_height, game_width)

        if 0 <= x - 1 < game_width and 0 <= y - 1 < game_height and self.game_flag[y - 1][x - 1] != -1:
            self.expand(x - 1, y - 1, game_height, game_width)
        
        if 0 <= x - 1 < game_width and self.game_flag[y][x - 1] != -1:
            self.expand(x - 1, y, game_height, game_width)

        if 0 <= x - 1 < game_width and 0 <= y + 1 < game_height and self.game_flag[y + 1][x - 1] != -1:
            self.expand(x - 1, y + 1, game_height, game_width)
    
    def timeStr(self):
        now_time = time.time() - self.start_time
        hour = now_time / 3600
        minute = now_time % 3600 / 60
        second = now_time % 3600 % 60
        return f'{int(hour):02} : {int(minute):02} : {int(second):02}'
    
    def event_detect(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.events['quit'] = True
            if event.type == pygame.MOUSEBUTTONDOWN:
                if pygame.mouse.get_pressed()[0]:
                    self.events['is_left_key_down'] = True
                elif pygame.mouse.get_pressed()[2]:
                    self.events['is_right_key_down'] = True
            elif event.type == pygame.MOUSEBUTTONUP:
                self.events['is_left_key_down'] = False
                self.events['is_right_key_down'] = False
    
    def is_mouse_on_obj(self, boj_pos, boj_size):
        mouse_pos = pygame.mouse.get_pos()
        if boj_pos[0] <= mouse_pos[0] <= boj_pos[0] + boj_size[0] and boj_pos[1] <= mouse_pos[1] <= boj_pos[1] + boj_size[1]:
            return True
        else:
            return False
            
    def draw_text_on_obj(self, text, font_size, screen, boj_pos, boj_size, text_collor):
        font = pygame.font.Font(None, font_size)
        text_surface = font.render(text, True, text_collor)
        text_rect = text_surface.get_rect()
        text_rect.center = (boj_pos[0] + boj_size[0] // 2, boj_pos[1] + boj_size[1] // 2)
        screen.blit(text_surface, text_rect)

    def draw_slider(self, screen, collor, slider_pos, slider_size, controller_collor, controller_X):
        pygame.draw.rect(screen, collor, (slider_pos[0], slider_pos[1], slider_size[0], slider_size[1]))
        pygame.draw.rect(screen, controller_collor, (controller_X - 10, slider_pos[1] - 5, 20, 20), border_radius=10)


if __name__ == '__main__':
    Minesweeper().start()