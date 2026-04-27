"""
道具效果系统模块
"""
import pygame.time
from typing import Dict, List, Any
from snake_game.entities.powerup import PowerUpType

class PowerUpEffects:
    """道具效果管理器"""
    
    EFFECT_NAMES = {
        PowerUpType.SPEED: "加速",
        PowerUpType.GHOST: "穿墙",
        PowerUpType.SLOW: "减速",
        PowerUpType.DOUBLE_SCORE: "双倍分数",
        PowerUpType.SHIELD: "护盾"
    }
    
    def __init__(self):
        self.active_effects: Dict[PowerUpType, int] = {}
        self.speed_multiplier = 1.0
        self.score_multiplier = 1.0
        self.is_ghost_mode = False
        self.is_slow_mode = False
        self.has_shield = False
    
    def apply(self, powerup_type: PowerUpType) -> None:
        """应用道具效果"""
        import pygame.time
        
        current_time = pygame.time.get_ticks()
        duration = self._get_duration(powerup_type)
        end_time = current_time + duration
        
        self.active_effects[powerup_type] = end_time
        self._update_effect_flags()
    
    def _get_duration(self, powerup_type: PowerUpType) -> int:
        """获取道具持续时间"""
        durations = {
            PowerUpType.SPEED: 5000,
            PowerUpType.GHOST: 3000,
            PowerUpType.SLOW: 4000,
            PowerUpType.DOUBLE_SCORE: 8000,
            PowerUpType.SHIELD: 6000
        }
        return durations.get(powerup_type, 5000)
    
    def _update_effect_flags(self) -> None:
        """更新效果标志"""
        self.speed_multiplier = 1.0
        self.score_multiplier = 1.0
        self.is_ghost_mode = False
        self.is_slow_mode = False
        self.has_shield = False
        
        import pygame.time
        current_time = pygame.time.get_ticks()
        
        for powerup_type, end_time in self.active_effects.items():
            if end_time > current_time:
                if powerup_type == PowerUpType.SPEED:
                    self.speed_multiplier = 1.5
                elif powerup_type == PowerUpType.SLOW:
                    self.is_slow_mode = True
                    self.speed_multiplier = 0.7
                elif powerup_type == PowerUpType.GHOST:
                    self.is_ghost_mode = True
                elif powerup_type == PowerUpType.DOUBLE_SCORE:
                    self.score_multiplier = 2.0
                elif powerup_type == PowerUpType.SHIELD:
                    self.has_shield = True
    
    def update(self) -> None:
        """更新效果状态（移除过期效果）"""
        import pygame.time
        current_time = pygame.time.get_ticks()
        
        expired_types = [
            ptype for ptype, end_time in self.active_effects.items()
            if end_time <= current_time
        ]
        
        for ptype in expired_types:
            del self.active_effects[ptype]
        
        if expired_types:
            self._update_effect_flags()
    
    def reset(self) -> None:
        """重置所有效果"""
        self.active_effects.clear()
        self.speed_multiplier = 1.0
        self.score_multiplier = 1.0
        self.is_ghost_mode = False
        self.is_slow_mode = False
        self.has_shield = False
    
    def get_speed_multiplier(self) -> float:
        """获取速度倍数"""
        return self.speed_multiplier
    
    def get_score_multiplier(self) -> float:
        """获取分数倍数"""
        return self.score_multiplier
    
    def is_ghost(self) -> bool:
        """是否为穿墙模式"""
        return self.is_ghost_mode
    
    def is_slowing_down(self) -> bool:
        """是否为减速状态"""
        return self.is_slow_mode
    
    def has_active_shield(self) -> bool:
        """是否有护盾"""
        return self.has_shield
    
    def get_active_effects(self) -> Dict[str, int]:
        """获取激活的效果及其剩余时间"""
        import pygame.time
        current_time = pygame.time.get_ticks()
        
        result = {}
        for powerup_type, end_time in self.active_effects.items():
            if end_time > current_time:
                remaining = end_time - current_time
                name = self.EFFECT_NAMES.get(powerup_type, str(powerup_type))
                result[name] = remaining
        
        return result
    
    def has_active_effect(self, powerup_type: PowerUpType) -> bool:
        """检查是否有特定效果激活"""
        import pygame.time
        current_time = pygame.time.get_ticks()
        
        if powerup_type in self.active_effects:
            return self.active_effects[powerup_type] > current_time
        
        return False
