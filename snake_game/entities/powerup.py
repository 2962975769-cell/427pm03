"""
道具实体模块
"""
import random
from enum import Enum, auto
from typing import List, Tuple, Any, Set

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
        """统一接口：获取位置"""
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
    
    def _get_entity_position(self, entity: Any) -> Optional[Tuple[int, int]]:
        """统一获取实体位置的方法"""
        if hasattr(entity, 'get_position'):
            return entity.get_position()
        elif hasattr(entity, 'position'):
            return entity.position
        return None
    
    def maybe_spawn(self,
                     snake_body: List[Tuple[int, int]],
                     obstacles: List[Any],
                     food_position: Tuple[int, int]) -> None:
        """可能生成道具"""
        if len(self.powerups) >= self.MAX_POWERUPS:
            return
        
        if random.random() > self.SPAWN_CHANCE:
            return
        
        occupied_positions: Set[Tuple[int, int]] = set(snake_body)
        occupied_positions.add(food_position)
        
        for obstacle in obstacles:
            pos = self._get_entity_position(obstacle)
            if pos:
                occupied_positions.add(pos)
        
        for powerup in self.powerups:
            pos = self._get_entity_position(powerup)
            if pos:
                occupied_positions.add(pos)
        
        total_cells = self.grid_width * self.grid_height
        
        if len(occupied_positions) >= total_cells:
            return
        
        if len(occupied_positions) < total_cells * 0.3:
            self._spawn_random_try(occupied_positions)
        else:
            self._spawn_from_available(occupied_positions)
    
    def _spawn_random_try(self, occupied_positions: Set[Tuple[int, int]]) -> bool:
        """随机尝试生成（快速）"""
        max_attempts = 50
        
        for _ in range(max_attempts):
            x = random.randint(0, self.grid_width - 1)
            y = random.randint(0, self.grid_height - 1)
            pos = (x, y)
            
            if pos not in occupied_positions:
                return self._create_powerup(pos)
        
        return False
    
    def _spawn_from_available(self, occupied_positions: Set[Tuple[int, int]]) -> bool:
        """从可用位置生成"""
        available_positions: List[Tuple[int, int]] = []
        
        for x in range(self.grid_width):
            for y in range(self.grid_height):
                pos = (x, y)
                if pos not in occupied_positions:
                    available_positions.append(pos)
        
        if not available_positions:
            return False
        
        pos = random.choice(available_positions)
        return self._create_powerup(pos)
    
    def _create_powerup(self, position: Tuple[int, int]) -> bool:
        """创建道具"""
        powerup_types = list(PowerUpType)
        powerup_type = random.choice(powerup_types)
        
        powerup = PowerUp(
            position=position,
            powerup_type=powerup_type,
            grid_width=self.grid_width,
            grid_height=self.grid_height
        )
        self.powerups.append(powerup)
        return True
    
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
