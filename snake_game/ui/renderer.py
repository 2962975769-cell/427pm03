"""
UI渲染器模块
"""
import pygame
from typing import List, Tuple, Dict, Any
from snake_game.entities.snake import Snake
from snake_game.entities.food import Food
from snake_game.entities.obstacle import Obstacle, ObstacleType
from snake_game.entities.powerup import PowerUp, PowerUpType

class Colors:
    """颜色定义"""
    BLACK = (0, 0, 0)
    WHITE = (255, 255, 255)
    GREEN = (0, 255, 0)
    DARK_GREEN = (0, 155, 0)
    RED = (255, 0, 0)
    DARK_RED = (155, 0, 0)
    BLUE = (0, 0, 255)
    DARK_BLUE = (0, 0, 155)
    YELLOW = (255, 255, 0)
    ORANGE = (255, 165, 0)
    PURPLE = (255, 0, 255)
    CYAN = (0, 255, 255)
    GRAY = (128, 128, 128)
    LIGHT_GRAY = (200, 200, 200)
    DARK_GRAY = (64, 64, 64)
    GOLD = (255, 215, 0)

class Renderer:
    """游戏渲染器"""
    
    SCREEN_WIDTH = 800
    SCREEN_HEIGHT = 600
    GRID_WIDTH = 20
    GRID_HEIGHT = 20
    CELL_SIZE = 20
    
    def __init__(self):
        self.screen = pygame.display.set_mode((self.SCREEN_WIDTH, self.SCREEN_HEIGHT))
        pygame.display.set_caption("贪吃蛇游戏 - Snake Game")
        
        self.clock = pygame.time.Clock()
        self.font_large = pygame.font.SysFont('simhei', 36, bold=True)
        self.font_medium = pygame.font.SysFont('simhei', 24)
        self.font_small = pygame.font.SysFont('simhei', 18)
        
        self.offset_x = (self.SCREEN_WIDTH - self.GRID_WIDTH * self.CELL_SIZE) // 2
        self.offset_y = (self.SCREEN_HEIGHT - self.GRID_HEIGHT * self.CELL_SIZE) // 2
    
    def clear(self) -> None:
        """清空屏幕"""
        self.screen.fill(Colors.BLACK)
    
    def update(self) -> None:
        """更新显示"""
        pygame.display.flip()
    
    def draw_grid(self) -> None:
        """绘制网格"""
        for x in range(self.GRID_WIDTH + 1):
            start_x = self.offset_x + x * self.CELL_SIZE
            start_y = self.offset_y
            end_x = start_x
            end_y = self.offset_y + self.GRID_HEIGHT * self.CELL_SIZE
            pygame.draw.line(self.screen, Colors.DARK_GRAY, (start_x, start_y), (end_x, end_y), 1)
        
        for y in range(self.GRID_HEIGHT + 1):
            start_x = self.offset_x
            start_y = self.offset_y + y * self.CELL_SIZE
            end_x = self.offset_x + self.GRID_WIDTH * self.CELL_SIZE
            end_y = start_y
            pygame.draw.line(self.screen, Colors.DARK_GRAY, (start_x, start_y), (end_x, end_y), 1)
    
    def draw_snake(self, snake: Snake) -> None:
        """绘制蛇"""
        head = True
        for segment in snake.body:
            x, y = segment
            rect_x = self.offset_x + x * self.CELL_SIZE
            rect_y = self.offset_y + y * self.CELL_SIZE
            
            if head:
                pygame.draw.rect(self.screen, Colors.DARK_GREEN, 
                                (rect_x, rect_y, self.CELL_SIZE, self.CELL_SIZE))
                pygame.draw.rect(self.screen, Colors.GREEN,
                                (rect_x + 2, rect_y + 2, self.CELL_SIZE - 4, self.CELL_SIZE - 4))
                head = False
            else:
                pygame.draw.rect(self.screen, Colors.DARK_GREEN,
                                (rect_x, rect_y, self.CELL_SIZE, self.CELL_SIZE))
                pygame.draw.rect(self.screen, Colors.GREEN,
                                (rect_x + 1, rect_y + 1, self.CELL_SIZE - 2, self.CELL_SIZE - 2))
    
    def draw_food(self, food: Food) -> None:
        """绘制食物"""
        x, y = food.position
        rect_x = self.offset_x + x * self.CELL_SIZE
        rect_y = self.offset_y + y * self.CELL_SIZE
        
        pygame.draw.rect(self.screen, Colors.DARK_RED,
                        (rect_x, rect_y, self.CELL_SIZE, self.CELL_SIZE))
        pygame.draw.rect(self.screen, Colors.RED,
                        (rect_x + 2, rect_y + 2, self.CELL_SIZE - 4, self.CELL_SIZE - 4))
    
    def draw_obstacle(self, obstacle: Obstacle) -> None:
        """绘制障碍物"""
        x, y = obstacle.position
        rect_x = self.offset_x + x * self.CELL_SIZE
        rect_y = self.offset_y + y * self.CELL_SIZE
        
        if obstacle.obstacle_type == ObstacleType.STATIC:
            pygame.draw.rect(self.screen, Colors.DARK_BLUE,
                            (rect_x, rect_y, self.CELL_SIZE, self.CELL_SIZE))
            pygame.draw.rect(self.screen, Colors.BLUE,
                            (rect_x + 2, rect_y + 2, self.CELL_SIZE - 4, self.CELL_SIZE - 4))
        else:
            pygame.draw.rect(self.screen, Colors.ORANGE,
                            (rect_x, rect_y, self.CELL_SIZE, self.CELL_SIZE))
            pygame.draw.rect(self.screen, Colors.YELLOW,
                            (rect_x + 2, rect_y + 2, self.CELL_SIZE - 4, self.CELL_SIZE - 4))
    
    def draw_powerup(self, powerup: PowerUp) -> None:
        """绘制道具"""
        x, y = powerup.position
        rect_x = self.offset_x + x * self.CELL_SIZE
        rect_y = self.offset_y + y * self.CELL_SIZE
        color = powerup.get_color()
        
        pygame.draw.rect(self.screen, color,
                        (rect_x, rect_y, self.CELL_SIZE, self.CELL_SIZE))
        pygame.draw.rect(self.screen, Colors.WHITE,
                        (rect_x + 4, rect_y + 4, self.CELL_SIZE - 8, self.CELL_SIZE - 8), 2)
    
    def draw_score(self, score: int) -> None:
        """绘制分数"""
        score_text = self.font_medium.render(f"分数: {score}", True, Colors.WHITE)
        self.screen.blit(score_text, (10, 10))
    
    def draw_combo(self, combo: int) -> None:
        """绘制连击"""
        if combo > 0:
            combo_text = self.font_medium.render(f"连击: x{combo}", True, Colors.YELLOW)
            self.screen.blit(combo_text, (10, 40))
    
    def draw_active_powerups(self, active_powerups: Dict[str, int]) -> None:
        """绘制激活的道具"""
        y_offset = 70
        for powerup_name, remaining in active_powerups.items():
            text = self.font_small.render(f"{powerup_name}: {remaining/1000:.1f}s", True, Colors.CYAN)
            self.screen.blit(text, (10, y_offset))
            y_offset += 25
    
    def draw_menu(self) -> None:
        """绘制主菜单"""
        title = self.font_large.render("贪吃蛇游戏", True, Colors.GREEN)
        title_rect = title.get_rect(center=(self.SCREEN_WIDTH // 2, 150))
        self.screen.blit(title, title_rect)
        
        option1 = self.font_medium.render("1. 开始游戏", True, Colors.WHITE)
        option1_rect = option1.get_rect(center=(self.SCREEN_WIDTH // 2, 250))
        self.screen.blit(option1, option1_rect)
        
        option2 = self.font_medium.render("2. 最高分", True, Colors.WHITE)
        option2_rect = option2.get_rect(center=(self.SCREEN_WIDTH // 2, 300))
        self.screen.blit(option2, option2_rect)
        
        instruction = self.font_small.render("按 ESC 退出游戏", True, Colors.GRAY)
        instruction_rect = instruction.get_rect(center=(self.SCREEN_WIDTH // 2, 450))
        self.screen.blit(instruction, instruction_rect)
        
        controls = self.font_small.render("控制: 方向键 或 WASD", True, Colors.GRAY)
        controls_rect = controls.get_rect(center=(self.SCREEN_WIDTH // 2, 480))
        self.screen.blit(controls, controls_rect)
    
    def draw_difficulty_select(self) -> None:
        """绘制难度选择"""
        title = self.font_large.render("选择难度", True, Colors.GREEN)
        title_rect = title.get_rect(center=(self.SCREEN_WIDTH // 2, 150))
        self.screen.blit(title, title_rect)
        
        easy = self.font_medium.render("1. 简单 (无障碍物)", True, Colors.WHITE)
        easy_rect = easy.get_rect(center=(self.SCREEN_WIDTH // 2, 250))
        self.screen.blit(easy, easy_rect)
        
        medium = self.font_medium.render("2. 中等 (静态障碍物)", True, Colors.WHITE)
        medium_rect = medium.get_rect(center=(self.SCREEN_WIDTH // 2, 300))
        self.screen.blit(medium, medium_rect)
        
        hard = self.font_medium.render("3. 困难 (动态障碍物)", True, Colors.WHITE)
        hard_rect = hard.get_rect(center=(self.SCREEN_WIDTH // 2, 350))
        self.screen.blit(hard, hard_rect)
        
        back = self.font_small.render("按 ESC 返回", True, Colors.GRAY)
        back_rect = back.get_rect(center=(self.SCREEN_WIDTH // 2, 450))
        self.screen.blit(back, back_rect)
    
    def draw_paused(self) -> None:
        """绘制暂停界面"""
        overlay = pygame.Surface((self.SCREEN_WIDTH, self.SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(Colors.BLACK)
        self.screen.blit(overlay, (0, 0))
        
        paused_text = self.font_large.render("游戏暂停", True, Colors.YELLOW)
        paused_rect = paused_text.get_rect(center=(self.SCREEN_WIDTH // 2, 250))
        self.screen.blit(paused_text, paused_rect)
        
        continue_text = self.font_medium.render("按 空格键 继续", True, Colors.WHITE)
        continue_rect = continue_text.get_rect(center=(self.SCREEN_WIDTH // 2, 320))
        self.screen.blit(continue_text, continue_rect)
        
        menu_text = self.font_medium.render("按 ESC 返回菜单", True, Colors.WHITE)
        menu_rect = menu_text.get_rect(center=(self.SCREEN_WIDTH // 2, 360))
        self.screen.blit(menu_text, menu_rect)
    
    def draw_game_over(self, score: int) -> None:
        """绘制游戏结束界面"""
        overlay = pygame.Surface((self.SCREEN_WIDTH, self.SCREEN_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill(Colors.BLACK)
        self.screen.blit(overlay, (0, 0))
        
        game_over_text = self.font_large.render("游戏结束", True, Colors.RED)
        game_over_rect = game_over_text.get_rect(center=(self.SCREEN_WIDTH // 2, 200))
        self.screen.blit(game_over_text, game_over_rect)
        
        score_text = self.font_medium.render(f"最终分数: {score}", True, Colors.WHITE)
        score_rect = score_text.get_rect(center=(self.SCREEN_WIDTH // 2, 280))
        self.screen.blit(score_text, score_rect)
        
        restart_text = self.font_medium.render("按 空格键 返回菜单", True, Colors.WHITE)
        restart_rect = restart_text.get_rect(center=(self.SCREEN_WIDTH // 2, 350))
        self.screen.blit(restart_text, restart_rect)
        
        exit_text = self.font_small.render("按 ESC 退出", True, Colors.GRAY)
        exit_rect = exit_text.get_rect(center=(self.SCREEN_WIDTH // 2, 420))
        self.screen.blit(exit_text, exit_rect)
    
    def draw_highscores(self, highscores: List[Dict[str, Any]]) -> None:
        """绘制最高分界面"""
        title = self.font_large.render("最高分", True, Colors.GOLD)
        title_rect = title.get_rect(center=(self.SCREEN_WIDTH // 2, 100))
        self.screen.blit(title, title_rect)
        
        if not highscores:
            no_scores = self.font_medium.render("暂无记录", True, Colors.GRAY)
            no_scores_rect = no_scores.get_rect(center=(self.SCREEN_WIDTH // 2, 250))
            self.screen.blit(no_scores, no_scores_rect)
        else:
            y_offset = 160
            for i, score_data in enumerate(highscores[:10]):
                score = score_data.get('score', 0)
                difficulty = score_data.get('difficulty', 'unknown')
                date = score_data.get('date', '')
                
                text = self.font_medium.render(
                    f"{i+1}. {score} 分 - {difficulty} - {date}",
                    True, Colors.WHITE
                )
                text_rect = text.get_rect(center=(self.SCREEN_WIDTH // 2, y_offset))
                self.screen.blit(text, text_rect)
                y_offset += 35
        
        back = self.font_small.render("按 ESC 返回", True, Colors.GRAY)
        back_rect = back.get_rect(center=(self.SCREEN_WIDTH // 2, 500))
        self.screen.blit(back, back_rect)
