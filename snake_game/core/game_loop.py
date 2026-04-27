"""
游戏核心循环模块
"""
import pygame
from enum import Enum, auto
from typing import Optional
from snake_game.core.state_manager import StateManager
from snake_game.entities.entity_manager import EntityManager
from snake_game.systems.collision_system import CollisionSystem
from snake_game.systems.spatial_partitioning import SpatialPartitioning
from snake_game.systems.input_system import InputSystem
from snake_game.ui.renderer import Renderer
from snake_game.utils.difficulty import DifficultySystem
from snake_game.utils.combo_system import ComboSystem
from snake_game.utils.powerup_effects import PowerUpEffects
from snake_game.utils.score_manager import ScoreManager
from snake_game.entities.snake import Snake
from snake_game.entities.food import Food
from snake_game.entities.obstacle import ObstacleManager
from snake_game.entities.powerup import PowerUpManager

class GameState(Enum):
    MENU = auto()
    PLAYING = auto()
    PAUSED = auto()
    GAME_OVER = auto()
    HIGHSCORES = auto()
    DIFFICULTY_SELECT = auto()

class GameLoop:
    """游戏主循环类"""
    
    def __init__(self, renderer: Renderer, score_manager: ScoreManager):
        self.renderer = renderer
        self.score_manager = score_manager
        
        self.state_manager = StateManager()
        self.entity_manager = EntityManager()
        self.collision_system = CollisionSystem()
        self.spatial_partitioning = SpatialPartitioning()
        self.input_system = InputSystem()
        self.difficulty_system = DifficultySystem()
        self.combo_system = ComboSystem()
        self.powerup_effects = PowerUpEffects()
        self.obstacle_manager = ObstacleManager()
        self.powerup_manager = PowerUpManager()
        
        self.clock = pygame.time.Clock()
        self.running = True
        
        self.snake: Optional[Snake] = None
        self.food: Optional[Food] = None
        self.score = 0
        self.current_difficulty = None
        
        self._initialize_entities()
    
    def _initialize_entities(self):
        """初始化游戏实体"""
        self.snake = Snake()
        self.food = Food()
        
        self.entity_manager.add_entity(self.snake)
        self.entity_manager.add_entity(self.food)
    
    def run(self):
        """运行游戏主循环"""
        while self.running:
            self._handle_events()
            self._update()
            self._render()
            self.clock.tick(self.difficulty_system.get_fps())
    
    def _handle_events(self):
        """处理输入事件"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                self._handle_key_press(event.key)
    
    def _handle_key_press(self, key):
        """处理按键事件"""
        current_state = self.state_manager.get_current_state()
        
        if current_state == GameState.MENU:
            self._handle_menu_input(key)
        elif current_state == GameState.PLAYING:
            self._handle_playing_input(key)
        elif current_state == GameState.PAUSED:
            self._handle_paused_input(key)
        elif current_state == GameState.GAME_OVER:
            self._handle_game_over_input(key)
        elif current_state == GameState.HIGHSCORES:
            self._handle_highscores_input(key)
        elif current_state == GameState.DIFFICULTY_SELECT:
            self._handle_difficulty_input(key)
    
    def _handle_menu_input(self, key):
        """处理菜单输入"""
        if key == pygame.K_1:
            self.state_manager.set_state(GameState.DIFFICULTY_SELECT)
        elif key == pygame.K_2:
            self.state_manager.set_state(GameState.HIGHSCORES)
        elif key == pygame.K_ESCAPE:
            self.running = False
    
    def _handle_playing_input(self, key):
        """处理游戏中输入"""
        if key == pygame.K_ESCAPE:
            self.state_manager.set_state(GameState.PAUSED)
        else:
            direction = self.input_system.get_direction(key)
            if direction:
                self.snake.change_direction(direction)
    
    def _handle_paused_input(self, key):
        """处理暂停输入"""
        if key == pygame.K_SPACE:
            self.state_manager.set_state(GameState.PLAYING)
        elif key == pygame.K_ESCAPE:
            self.state_manager.set_state(GameState.MENU)
            self._reset_game()
    
    def _handle_game_over_input(self, key):
        """处理游戏结束输入"""
        if key == pygame.K_SPACE:
            self.state_manager.set_state(GameState.MENU)
            self._reset_game()
        elif key == pygame.K_ESCAPE:
            self.running = False
    
    def _handle_highscores_input(self, key):
        """处理最高分输入"""
        if key == pygame.K_ESCAPE:
            self.state_manager.set_state(GameState.MENU)
    
    def _handle_difficulty_input(self, key):
        """处理难度选择输入"""
        if key == pygame.K_1:
            self._start_game('easy')
        elif key == pygame.K_2:
            self._start_game('medium')
        elif key == pygame.K_3:
            self._start_game('hard')
        elif key == pygame.K_ESCAPE:
            self.state_manager.set_state(GameState.MENU)
    
    def _start_game(self, difficulty: str):
        """开始游戏"""
        self.current_difficulty = difficulty
        self.difficulty_system.set_difficulty(difficulty)
        self._reset_game()
        self.state_manager.set_state(GameState.PLAYING)
    
    def _reset_game(self):
        """重置游戏状态"""
        self.score = 0
        self.combo_system.reset()
        self.powerup_effects.reset()
        self.obstacle_manager.reset()
        self.powerup_manager.reset()
        
        if self.snake:
            self.snake.reset()
        if self.food:
            self.food.respawn(
                self.snake.body if self.snake else [],
                self.obstacle_manager.get_obstacles(),
                self.powerup_manager.get_powerups()
            )
    
    def _update(self):
        """更新游戏状态"""
        current_state = self.state_manager.get_current_state()
        
        if current_state == GameState.PLAYING:
            self._update_game()
    
    def _update_game(self):
        """更新游戏逻辑"""
        self.powerup_effects.update()
        self.snake.update(self.powerup_effects.is_slowing_down())
        self.obstacle_manager.update()
        self.powerup_manager.update()
        
        self.spatial_partitioning.clear()
        self.spatial_partitioning.insert(self.snake.get_head_position(), 'snake')
        for segment in self.snake.body[1:]:
            self.spatial_partitioning.insert(segment, 'snake_body')
        self.spatial_partitioning.insert(self.food.position, 'food')
        for obstacle in self.obstacle_manager.get_obstacles():
            self.spatial_partitioning.insert(obstacle.position, 'obstacle')
        for powerup in self.powerup_manager.get_powerups():
            self.spatial_partitioning.insert(powerup.position, 'powerup')
        
        self._check_collisions()
        
        self.powerup_manager.maybe_spawn(
            self.snake.body,
            self.obstacle_manager.get_obstacles(),
            self.food.position
        )
        self.obstacle_manager.maybe_spawn_dynamic(
            self.snake.body,
            self.powerup_manager.get_powerups(),
            self.food.position
        )
    
    def _check_collisions(self):
        """检查碰撞"""
        head = self.snake.get_head_position()
        
        if not self.powerup_effects.is_ghost():
            if self.collision_system.check_boundary_collision(head, self.renderer.grid_width, self.renderer.grid_height):
                self._game_over()
                return
            
            if self.collision_system.check_self_collision(self.snake.body):
                self._game_over()
                return
            
            for obstacle in self.obstacle_manager.get_obstacles():
                if self.collision_system.check_position_collision(head, obstacle.position):
                    self._game_over()
                    return
        else:
            head = self.collision_system.wrap_around(head, self.renderer.grid_width, self.renderer.grid_height)
            self.snake.body[0] = head
        
        if self.collision_system.check_position_collision(head, self.food.position):
            self._eat_food()
        
        for powerup in self.powerup_manager.get_powerups():
            if self.collision_system.check_position_collision(head, powerup.position):
                self._collect_powerup(powerup)
                self.powerup_manager.remove_powerup(powerup)
                break
    
    def _eat_food(self):
        """吃食物"""
        self.snake.grow()
        
        base_score = self.difficulty_system.get_score_value()
        combo_multiplier = self.combo_system.get_multiplier()
        total_score = int(base_score * combo_multiplier)
        self.score += total_score
        
        self.combo_system.increment()
        
        self.food.respawn(
            self.snake.body,
            self.obstacle_manager.get_obstacles(),
            self.powerup_manager.get_powerups()
        )
        
        self.difficulty_system.increase_speed_if_needed(self.score)
    
    def _collect_powerup(self, powerup):
        """收集道具"""
        self.powerup_effects.apply(powerup.powerup_type)
    
    def _game_over(self):
        """游戏结束"""
        if self.score > 0:
            self.score_manager.save_score(self.score, self.current_difficulty)
        
        self.state_manager.set_state(GameState.GAME_OVER)
    
    def _render(self):
        """渲染游戏"""
        self.renderer.clear()
        
        current_state = self.state_manager.get_current_state()
        
        if current_state == GameState.MENU:
            self.renderer.draw_menu()
        elif current_state == GameState.PLAYING:
            self._render_game()
        elif current_state == GameState.PAUSED:
            self._render_game()
            self.renderer.draw_paused()
        elif current_state == GameState.GAME_OVER:
            self._render_game()
            self.renderer.draw_game_over(self.score)
        elif current_state == GameState.HIGHSCORES:
            self.renderer.draw_highscores(self.score_manager.get_high_scores())
        elif current_state == GameState.DIFFICULTY_SELECT:
            self.renderer.draw_difficulty_select()
        
        self.renderer.update()
    
    def _render_game(self):
        """渲染游戏场景"""
        self.renderer.draw_grid()
        
        for obstacle in self.obstacle_manager.get_obstacles():
            self.renderer.draw_obstacle(obstacle)
        
        self.renderer.draw_snake(self.snake)
        self.renderer.draw_food(self.food)
        
        for powerup in self.powerup_manager.get_powerups():
            self.renderer.draw_powerup(powerup)
        
        self.renderer.draw_score(self.score)
        self.renderer.draw_combo(self.combo_system.get_count())
        self.renderer.draw_active_powerups(self.powerup_effects.get_active_effects())
