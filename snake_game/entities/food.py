"""
食物实体模块
"""
import random
from typing import List, Tuple, Any, Optional, Set

class Food:
    """食物类"""
    
    def __init__(self, grid_width: int = 20, grid_height: int = 20):
        self.position: Tuple[int, int] = (0, 0)
        self.grid_width = grid_width
        self.grid_height = grid_height
        self.score_value = 10
    
    def get_position(self) -> Tuple[int, int]:
        """统一接口：获取位置"""
        return self.position
    
    def respawn(self, 
                snake_body: List[Tuple[int, int]], 
                obstacles: List[Any],
                powerups: List[Any] = None) -> bool:
        """在随机位置重新生成食物（避开蛇身、障碍物和道具）
        
        Returns:
            bool: 是否成功生成
        """
        occupied_positions: Set[Tuple[int, int]] = set(snake_body)
        
        for obstacle in obstacles:
            if hasattr(obstacle, 'position'):
                occupied_positions.add(obstacle.position)
            elif hasattr(obstacle, 'get_position'):
                pos = obstacle.get_position()
                if pos:
                    occupied_positions.add(pos)
        
        if powerups:
            for powerup in powerups:
                if hasattr(powerup, 'position'):
                    occupied_positions.add(powerup.position)
                elif hasattr(powerup, 'get_position'):
                    pos = powerup.get_position()
                    if pos:
                        occupied_positions.add(pos)
        
        total_cells = self.grid_width * self.grid_height
        
        if len(occupied_positions) >= total_cells:
            return False
        
        if len(occupied_positions) < total_cells * 0.3:
            return self._respawn_random_try(occupied_positions)
        else:
            return self._respawn_from_available(occupied_positions)
    
    def _respawn_random_try(self, occupied_positions: Set[Tuple[int, int]]) -> bool:
        """随机尝试法：适合空位较多时"""
        max_attempts = 100
        
        for _ in range(max_attempts):
            x = random.randint(0, self.grid_width - 1)
            y = random.randint(0, self.grid_height - 1)
            pos = (x, y)
            
            if pos not in occupied_positions:
                self.position = pos
                return True
        
        return self._respawn_from_available(occupied_positions)
    
    def _respawn_from_available(self, occupied_positions: Set[Tuple[int, int]]) -> bool:
        """从可用位置列表中选择：适合空位较少时"""
        available_positions: List[Tuple[int, int]] = []
        
        for x in range(self.grid_width):
            for y in range(self.grid_height):
                pos = (x, y)
                if pos not in occupied_positions:
                    available_positions.append(pos)
        
        if not available_positions:
            safe_positions: List[Tuple[int, int]] = []
            for x in range(self.grid_width):
                for y in range(self.grid_height):
                    pos = (x, y)
                    snake_body_set = set()
                    if hasattr(self, '_last_snake_body'):
                        snake_body_set = set(self._last_snake_body)
                    if pos not in snake_body_set:
                        safe_positions.append(pos)
            
            if safe_positions:
                self.position = random.choice(safe_positions)
                return True
            return False
        
        self.position = random.choice(available_positions)
        return True
    
    def set_grid_size(self, width: int, height: int) -> None:
        """设置网格大小"""
        self.grid_width = width
        self.grid_height = height
