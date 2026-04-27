"""
UI渲染器模块
"""
import pygame
import sys
from typing import List, Tuple, Dict, Any, Optional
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
    SNAKE_BORDER = 2
    FOOD_BORDER = 2
    OBSTACLE_BORDER = 2
    POWERUP_BORDER = 4
    
    FONT_NAMES = ['simhei', 'microsoftyahei', 'msyh', 'fangsong', 
                  'nsimsun', 'simsun', 'arialunicode', 
                  'dejavusans', 'freesans', 'arial']
    
    def __init__(self):
        self.screen = pygame.display.set_mode((self.SCREEN_WIDTH, self.SCREEN_HEIGHT))
        pygame.display.set_caption("贪吃蛇游戏 - Snake Game")
        
        self.clock = pygame.time.Clock()
        
        self.font_large = self._load_font(36, bold=True)
        self.font_medium = self._load_font(24)
        self.font_small = self._load_font(18)
        
        self.offset_x = (self.SCREEN_WIDTH - self.GRID_WIDTH * self.CELL_SIZE) // 2
        self.offset_y = (self.SCREEN_HEIGHT - self.GRID_HEIGHT * self.CELL_SIZE) // 2
    
    def _load_font(self, size: int, bold: bool = False) -> pygame.font.Font:
        """加载字体（带fallback机制）
        
        Args:
            size: 字体大小
            bold: 是否加粗
            
        Returns:
            加载的字体对象
        """
        for font_name in self.FONT_NAMES:
            try:
                font = pygame.font.SysFont(font_name, size, bold=bold)
                test_surface = font.render("测试", True, Colors.WHITE)
                if test_surface.get_width() > 0:
                    return font
            except Exception:
                continue
        
        default_font = pygame.font.SysFont(None, size, bold=bold)
        return default_font
    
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
    
    def _draw_cell(self, x: int, y: int, outer_color: Tuple[int, int, int], 
                    inner_color: Tuple[int, int, int], 
                    border: int) -> None:
        """绘制单元格
        
        Args:
            x: 网格x坐标
            y: 网格y坐标
            outer_color: 外框颜色
            inner_color: 内部颜色
            border: 边框大小
        """
        rect_x = self.offset_x + x * self.CELL_SIZE
        rect_y = self.offset_y + y * self.CELL_SIZE
        
        pygame.draw.rect(self.screen, outer_color,
                        (rect_x, rect_y, self.CELL_SIZE, self.CELL_SIZE))
        
        if border > 0:
            inner_rect = (
                rect_x + border,
                rect_y + border,
                self.CELL_SIZE - 2 * border,
                self.CELL_SIZE - 2 * border
            )
            pygame.draw.rect(self.screen, inner_color, inner_rect)
    
    def draw_snake(self, snake: Snake) -> None:
        """绘制蛇"""
        if not snake or not snake.body:
            return
        
        head = True
        for segment in snake.body:
            x, y = segment
            
            if head:
                self._draw_cell(x, y, Colors.DARK_GREEN, Colors.GREEN, self.SNAKE_BORDER)
                head = False
            else:
                self._draw_cell(x, y, Colors.DARK_GREEN, Colors.GREEN, self.SNAKE_BORDER)
    
    def draw_food(self, food: Food) -> None:
        """绘制食物"""
        if not food:
            return
        
        x, y = food.position
        self._draw_cell(x, y, Colors.DARK_RED, Colors.RED, self.FOOD_BORDER)
    
    def draw_obstacle(self, obstacle: Obstacle) -> None:
        """绘制障碍物"""
        if not obstacle:
            return
        
        x, y = obstacle.position
        
        if obstacle.obstacle_type == ObstacleType.STATIC:
            self._draw_cell(x, y, Colors.DARK_BLUE, Colors.BLUE, self.OBSTACLE_BORDER)
        else:
            self._draw_cell(x, y, Colors.ORANGE, Colors.YELLOW, self.OBSTACLE_BORDER)
    
    def draw_powerup(self, powerup: PowerUp) -> None:
        """绘制道具"""
        if not powerup:
            return
        
        x, y = powerup.position
        color = powerup.get_color()
        
        self._draw_cell(x, y, color, Colors.WHITE, self.POWERUP_BORDER)
    
    def draw_score(self, score: int) -> None:
        """绘制分数"""
        try:
            score_text = self.font_medium.render(f"分数: {score}", True, Colors.WHITE)
            self.screen.blit(score_text, (10, 10))
        except Exception as e:
            pass
    
    def draw_combo(self, combo: int) -> None:
        """绘制连击"""
        if combo > 0:
            try:
                combo_text = self.font_medium.render(f"连击: x{combo}", True, Colors.YELLOW)
                self.screen.blit(combo_text, (10, 40))
            except Exception:
                pass
    
    def draw_active_powerups(self, active_powerups: Dict[str, int]) -> None:
        """绘制激活的道具"""
        y_offset = 70
        for powerup_name, remaining in active_powerups.items():
            try:
                text = self.font_small.render(f"{powerup_name}: {remaining/1000:.1f}s", True, Colors.CYAN)
                self.screen.blit(text, (10, y_offset))
                y_offset += 25
            except Exception:
                pass
    
    def draw_menu(self) -> None:
        """绘制主菜单"""
        try:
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
        except Exception:
            pass
    
    def draw_difficulty_select(self) -> None:
        """绘制难度选择"""
        try:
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
        except Exception:
            pass
    
    def draw_paused(self) -> None:
        """绘制暂停界面"""
        try:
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
        except Exception:
            pass
    
    def draw_game_over(self, score: int) -> None:
        """绘制游戏结束界面"""
        try:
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
        except Exception:
            pass
    
    def draw_highscores(self, highscores: List[Dict[str, Any]]) -> None:
        """绘制最高分界面"""
        try:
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
        except Exception:
            pass
