"""
食物实体模块
"""
import random
from typing import List, Tuple, Any

class Food:
    """食物类"""
    
    def __init__(self, grid_width: int = 20, grid_height: int = 20):
        self.position: Tuple[int, int] = (0, 0)
        self.grid_width = grid_width
        self.grid_height = grid_height
        self.score_value = 10
    
    def respawn(self, 
                snake_body: List[Tuple[int, int]], 
                obstacles: List[Any],
                powerups: List[Any] = None) -> None:
        """在随机位置重新生成食物（避开蛇身、障碍物和道具）"""
        occupied_positions = set(snake_body)
        
        for obstacle in obstacles:
            occupied_positions.add(obstacle.position)
        
        if powerups:
            for powerup in powerups:
                occupied_positions.add(powerup.position)
        
        available_positions = [
            (x, y) 
            for x in range(self.grid_width)
            for y in range(self.grid_height)
            if (x, y) not in occupied_positions
        ]
        
        if available_positions:
            self.position = random.choice(available_positions)
        else:
            safe_positions = [
                (x, y) 
                for x in range(self.grid_width)
                for y in range(self.grid_height)
                if (x, y) not in snake_body
            ]
            self.position = random.choice(safe_positions)
    
    def get_position(self) -> Tuple[int, int]:
        """获取食物位置"""
        return self.position
    
    def set_grid_size(self, width: int, height: int) -> None:
        """设置网格大小"""
        self.grid_width = width
        self.grid_height = height
