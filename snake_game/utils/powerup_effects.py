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
    
    EFFECT_PRIORITY = {
        PowerUpType.SPEED: 2,
        PowerUpType.SLOW: 2,
        PowerUpType.GHOST: 3,
        PowerUpType.DOUBLE_SCORE: 1,
        PowerUpType.SHIELD: 4
    }
    
    MUTUALLY_EXCLUSIVE = {
        PowerUpType.SPEED: {PowerUpType.SLOW},
        PowerUpType.SLOW: {PowerUpType.SPEED}
    }
    
    def __init__(self):
        self.active_effects: Dict[PowerUpType, int] = {}
        self.speed_multiplier = 1.0
        self.score_multiplier = 1.0
        self.is_ghost_mode = False
        self.is_slow_mode = False
        self.has_shield = False
        self._shield_consumed = False
    
    def apply(self, powerup_type: PowerUpType) -> None:
        """应用道具效果"""
        current_time = pygame.time.get_ticks()
        duration = self._get_duration(powerup_type)
        end_time = current_time + duration
        
        conflicting_types = self.MUTUALLY_EXCLUSIVE.get(powerup_type, set())
        for conflicting in conflicting_types:
            if conflicting in self.active_effects:
                del self.active_effects[conflicting]
        
        if powerup_type in self.active_effects:
            existing_end = self.active_effects[powerup_type]
            self.active_effects[powerup_type] = max(existing_end, end_time)
        else:
            self.active_effects[powerup_type] = end_time
        
        if powerup_type == PowerUpType.SHIELD:
            self._shield_consumed = False
        
        self._update_effect_flags()
    
    def consume_shield(self) -> bool:
        """消耗护盾（被碰撞时调用）
        
        Returns:
            bool: 是否成功消耗护盾
        """
        if not self.has_shield or self._shield_consumed:
            return False
        
        if PowerUpType.SHIELD in self.active_effects:
            del self.active_effects[PowerUpType.SHIELD]
        
        self._shield_consumed = True
        self._update_effect_flags()
        return True
    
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
        
        if not self._shield_consumed:
            has_active_shield = False
            current_time = pygame.time.get_ticks()
            if PowerUpType.SHIELD in self.active_effects:
                if self.active_effects[PowerUpType.SHIELD] > current_time:
                    has_active_shield = True
            self.has_shield = has_active_shield
        else:
            self.has_shield = False
        
        active_effects_list = [
            (ptype, end_time, self.EFFECT_PRIORITY.get(ptype, 0))
            for ptype, end_time in self.active_effects.items()
        ]
        
        active_effects_list.sort(key=lambda x: x[2], reverse=True)
        
        current_time = pygame.time.get_ticks()
        
        for powerup_type, end_time, priority in active_effects_list:
            if end_time <= current_time:
                continue
            
            if powerup_type == PowerUpType.SPEED:
                if self.speed_multiplier == 1.0:
                    self.speed_multiplier = 1.5
            elif powerup_type == PowerUpType.SLOW:
                if self.speed_multiplier == 1.0:
                    self.is_slow_mode = True
                    self.speed_multiplier = 0.7
            elif powerup_type == PowerUpType.GHOST:
                self.is_ghost_mode = True
            elif powerup_type == PowerUpType.DOUBLE_SCORE:
                self.score_multiplier = 2.0
            elif powerup_type == PowerUpType.SHIELD:
                pass
    
    def update(self) -> None:
        """更新效果状态（移除过期效果）"""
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
        self._shield_consumed = False
    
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
        return self.has_shield and not self._shield_consumed
    
    def get_active_effects(self) -> Dict[str, int]:
        """获取激活的效果及其剩余时间"""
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
        current_time = pygame.time.get_ticks()
        
        if powerup_type in self.active_effects:
            if powerup_type == PowerUpType.SHIELD and self._shield_consumed:
                return False
            return self.active_effects[powerup_type] > current_time
        
        return False
