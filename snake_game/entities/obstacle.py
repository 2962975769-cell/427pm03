"""
障碍物实体模块
"""
import random
from enum import Enum, auto
from typing import List, Tuple, Any, Optional, Set

class ObstacleType(Enum):
    STATIC = auto()
    DYNAMIC = auto()

class MovementPattern(Enum):
    HORIZONTAL = auto()
    VERTICAL = auto()
    RANDOM = auto()

class Obstacle:
    """障碍物类"""
    
    def __init__(self, 
                 position: Tuple[int, int],
                 obstacle_type: ObstacleType = ObstacleType.STATIC,
                 movement_pattern: MovementPattern = None,
                 grid_width: int = 20,
                 grid_height: int = 20):
        self.position = position
        self.obstacle_type = obstacle_type
        self.movement_pattern = movement_pattern
        self.grid_width = grid_width
        self.grid_height = grid_height
        self.movement_direction = 1
        self.movement_counter = 0
        self.movement_interval = 3
    
    def get_position(self) -> Tuple[int, int]:
        """统一接口：获取位置"""
        return self.position
    
    def update(self) -> None:
        """更新障碍物状态（动态障碍物移动）"""
        if self.obstacle_type != ObstacleType.DYNAMIC:
            return
        
        self.movement_counter += 1
        if self.movement_counter < self.movement_interval:
            return
        
        self.movement_counter = 0
        
        x, y = self.position
        
        if self.movement_pattern == MovementPattern.HORIZONTAL:
            new_x = x + self.movement_direction
            if new_x <= 0 or new_x >= self.grid_width - 1:
                self.movement_direction *= -1
                new_x = x + self.movement_direction
            self.position = (new_x, y)
        
        elif self.movement_pattern == MovementPattern.VERTICAL:
            new_y = y + self.movement_direction
            if new_y <= 0 or new_y >= self.grid_height - 1:
                self.movement_direction *= -1
                new_y = y + self.movement_direction
            self.position = (x, new_y)
        
        elif self.movement_pattern == MovementPattern.RANDOM:
            directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
            dx, dy = random.choice(directions)
            new_x = max(0, min(self.grid_width - 1, x + dx))
            new_y = max(0, min(self.grid_height - 1, y + dy))
            self.position = (new_x, new_y)

class ObstacleManager:
    """障碍物管理器"""
    
    def __init__(self, grid_width: int = 20, grid_height: int = 20):
        self.grid_width = grid_width
        self.grid_height = grid_height
        self.obstacles: List[Obstacle] = []
        self.difficulty_level = 'easy'
    
    def reset(self) -> None:
        """重置障碍物"""
        self.obstacles = []
        self._generate_static_obstacles()
    
    def set_difficulty(self, difficulty: str) -> None:
        """设置难度级别"""
        self.difficulty_level = difficulty
    
    def _is_in_safe_zone(self, x: int, y: int) -> bool:
        """检查位置是否在安全区域（蛇的初始位置附近）"""
        safe_margin = 3
        init_x, init_y = 10, 10
        
        return (abs(x - init_x) < safe_margin and abs(y - init_y) < safe_margin)
    
    def _is_near_boundary(self, x: int, y: int, margin: int = 2) -> bool:
        """检查位置是否靠近边界"""
        return (x < margin or x >= self.grid_width - margin or
                y < margin or y >= self.grid_height - margin)
    
    def _generate_static_obstacles(self) -> None:
        """根据难度生成静态障碍物"""
        obstacle_count = {
            'easy': 0,
            'medium': 5,
            'hard': 10
        }.get(self.difficulty_level, 0)
        
        if obstacle_count == 0:
            return
        
        occupied_positions: Set[Tuple[int, int]] = set()
        
        for _ in range(obstacle_count):
            for _ in range(100):
                x = random.randint(0, self.grid_width - 1)
                y = random.randint(0, self.grid_height - 1)
                pos = (x, y)
                
                if self._is_in_safe_zone(x, y):
                    continue
                
                if pos in occupied_positions:
                    continue
                
                occupied_positions.add(pos)
                obstacle = Obstacle(
                    position=pos,
                    obstacle_type=ObstacleType.STATIC,
                    grid_width=self.grid_width,
                    grid_height=self.grid_height
                )
                self.obstacles.append(obstacle)
                break
    
    def _is_valid_dynamic_spawn(self, x: int, y: int, 
                                   occupied_positions: Set[Tuple[int, int]],
                                   pattern: MovementPattern) -> bool:
        """检查动态障碍物生成位置是否有效
        
        确保动态障碍物有足够的移动空间
        """
        if self._is_in_safe_zone(x, y):
            return False
        
        if (x, y) in occupied_positions:
            return False
        
        if pattern == MovementPattern.HORIZONTAL:
            if self._is_near_boundary(x, y, margin=3):
                return False
        elif pattern == MovementPattern.VERTICAL:
            if self._is_near_boundary(x, y, margin=3):
                return False
        
        return True
    
    def maybe_spawn_dynamic(self, 
                             snake_body: List[Tuple[int, int]],
                             powerups: List[Any],
                             food_position: Tuple[int, int]) -> None:
        """根据分数和难度可能生成动态障碍物"""
        if self.difficulty_level != 'hard':
            return
        
        if random.random() > 0.01:
            return
        
        dynamic_count = len([
            o for o in self.obstacles 
            if o.obstacle_type == ObstacleType.DYNAMIC
        ])
        if dynamic_count >= 3:
            return
        
        occupied_positions: Set[Tuple[int, int]] = set(snake_body)
        occupied_positions.add(food_position)
        
        for obstacle in self.obstacles:
            occupied_positions.add(obstacle.position)
        
        for powerup in powerups:
            if hasattr(powerup, 'position'):
                occupied_positions.add(powerup.position)
            elif hasattr(powerup, 'get_position'):
                pos = powerup.get_position()
                if pos:
                    occupied_positions.add(pos)
        
        patterns = [MovementPattern.HORIZONTAL, MovementPattern.VERTICAL, MovementPattern.RANDOM]
        
        for _ in range(50):
            x = random.randint(0, self.grid_width - 1)
            y = random.randint(0, self.grid_height - 1)
            
            pattern = random.choice(patterns)
            
            if not self._is_valid_dynamic_spawn(x, y, occupied_positions, pattern):
                continue
            
            obstacle = Obstacle(
                position=(x, y),
                obstacle_type=ObstacleType.DYNAMIC,
                movement_pattern=pattern,
                grid_width=self.grid_width,
                grid_height=self.grid_height
            )
            self.obstacles.append(obstacle)
            break
    
    def update(self) -> None:
        """更新所有障碍物"""
        for obstacle in self.obstacles:
            obstacle.update()
    
    def get_obstacles(self) -> List[Obstacle]:
        """获取所有障碍物"""
        return self.obstacles
    
    def set_grid_size(self, width: int, height: int) -> None:
        """设置网格大小"""
        self.grid_width = width
        self.grid_height = height
