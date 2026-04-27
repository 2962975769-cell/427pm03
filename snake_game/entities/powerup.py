"""
道具实体模块
"""
import random
from enum import Enum, auto
from typing import List, Tuple, Any

class PowerUpType(Enum):
    SPEED = auto()
    GHOST = auto()
    SLOW = auto()
    DOUBLE_SCORE = auto()
    SHIELD = auto()

class PowerUp:
    """道具类"""
    
    DURATION = {
        PowerUpType.SPEED: 5000,
        PowerUpType.GHOST: 3000,
        PowerUpType.SLOW: 4000,
        PowerUpType.DOUBLE_SCORE: 8000,
        PowerUpType.SHIELD: 6000
    }
    
    COLORS = {
        PowerUpType.SPEED: (255, 165, 0),
        PowerUpType.GHOST: (128, 128, 128),
        PowerUpType.SLOW: (0, 255, 255),
        PowerUpType.DOUBLE_SCORE: (255, 215, 0),
        PowerUpType.SHIELD: (255, 0, 255)
    }
    
    NAMES = {
        PowerUpType.SPEED: "加速",
        PowerUpType.GHOST: "穿墙",
        PowerUpType.SLOW: "减速",
        PowerUpType.DOUBLE_SCORE: "双倍分数",
        PowerUpType.SHIELD: "护盾"
    }
    
    def __init__(self, 
                 position: Tuple[int, int],
                 powerup_type: PowerUpType,
                 grid_width: int = 20,
                 grid_height: int = 20):
        self.position = position
        self.powerup_type = powerup_type
        self.grid_width = grid_width
        self.grid_height = grid_height
        self.lifetime = 30
        self.age = 0
    
    def update(self) -> None:
        """更新道具状态"""
        self.age += 1
    
    def is_expired(self) -> bool:
        """检查道具是否过期"""
        return self.age >= self.lifetime
    
    def get_duration(self) -> int:
        """获取道具持续时间（毫秒）"""
        return self.DURATION.get(self.powerup_type, 5000)
    
    def get_color(self) -> Tuple[int, int, int]:
        """获取道具颜色"""
        return self.COLORS.get(self.powerup_type, (255, 255, 255))
    
    def get_name(self) -> str:
        """获取道具名称"""
        return self.NAMES.get(self.powerup_type, "未知")
    
    def get_position(self) -> Tuple[int, int]:
        """获取道具位置"""
        return self.position

class PowerUpManager:
    """道具管理器"""
    
    SPAWN_CHANCE = 0.02
    MAX_POWERUPS = 3
    
    def __init__(self, grid_width: int = 20, grid_height: int = 20):
        self.grid_width = grid_width
        self.grid_height = grid_height
        self.powerups: List[PowerUp] = []
    
    def reset(self) -> None:
        """重置道具管理器"""
        self.powerups = []
    
    def maybe_spawn(self,
                     snake_body: List[Tuple[int, int]],
                     obstacles: List[Any],
                     food_position: Tuple[int, int]) -> None:
        """可能生成道具"""
        if len(self.powerups) >= self.MAX_POWERUPS:
            return
        
        if random.random() > self.SPAWN_CHANCE:
            return
        
        occupied_positions = set(snake_body)
        occupied_positions.add(food_position)
        for obstacle in obstacles:
            occupied_positions.add(obstacle.position)
        for powerup in self.powerups:
            occupied_positions.add(powerup.position)
        
        for _ in range(50):
            x = random.randint(0, self.grid_width - 1)
            y = random.randint(0, self.grid_height - 1)
            pos = (x, y)
            
            if pos in occupied_positions:
                continue
            
            powerup_types = list(PowerUpType)
            powerup_type = random.choice(powerup_types)
            
            powerup = PowerUp(
                position=pos,
                powerup_type=powerup_type,
                grid_width=self.grid_width,
                grid_height=self.grid_height
            )
            self.powerups.append(powerup)
            break
    
    def update(self) -> None:
        """更新所有道具"""
        for powerup in self.powerups:
            powerup.update()
        
        self.powerups = [p for p in self.powerups if not p.is_expired()]
    
    def remove_powerup(self, powerup: PowerUp) -> None:
        """移除道具"""
        if powerup in self.powerups:
            self.powerups.remove(powerup)
    
    def get_powerups(self) -> List[PowerUp]:
        """获取所有道具"""
        return self.powerups
    
    def set_grid_size(self, width: int, height: int) -> None:
        """设置网格大小"""
        self.grid_width = width
        self.grid_height = height
