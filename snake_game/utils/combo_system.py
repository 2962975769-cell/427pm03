"""
连击奖励系统模块
"""
import pygame.time
from typing import Dict, Optional

class ComboSystem:
    """连击系统"""
    
    COMBO_MULTIPLIERS: Dict[int, float] = {
        0: 1.0,
        1: 1.0,
        2: 1.5,
        3: 2.0,
        4: 2.5,
        5: 3.0,
        6: 3.5,
        7: 4.0,
        8: 4.5,
        9: 5.0,
        10: 5.5
    }
    
    MAX_COMBO = 10
    COMBO_TIMEOUT = 5000
    
    def __init__(self):
        self.combo_count = 0
        self.last_eat_time = 0
        self.total_combo_bonus = 0
    
    def increment(self) -> None:
        """增加连击计数"""
        current_time = pygame.time.get_ticks()
        
        if self.last_eat_time > 0:
            time_since_last = current_time - self.last_eat_time
            if time_since_last > self.COMBO_TIMEOUT:
                self.reset()
        
        self.combo_count = min(self.combo_count + 1, self.MAX_COMBO)
        self.last_eat_time = current_time
        
        if self.combo_count >= 2:
            self.total_combo_bonus += self.get_bonus_points()
    
    def update_timeout(self) -> None:
        """检查并更新连击超时状态（每帧调用）"""
        if self.last_eat_time == 0:
            return
        
        current_time = pygame.time.get_ticks()
        time_since_last = current_time - self.last_eat_time
        
        if time_since_last > self.COMBO_TIMEOUT:
            self.reset()
    
    def reset(self) -> None:
        """重置连击计数"""
        self.combo_count = 0
        self.last_eat_time = 0
    
    def get_count(self) -> int:
        """获取当前连击数"""
        return self.combo_count
    
    def get_multiplier(self) -> float:
        """获取连击乘数"""
        if self.combo_count in self.COMBO_MULTIPLIERS:
            return self.COMBO_MULTIPLIERS[self.combo_count]
        
        max_key = max(self.COMBO_MULTIPLIERS.keys())
        return self.COMBO_MULTIPLIERS[max_key]
    
    def get_bonus_points(self) -> int:
        """获取额外奖励分数"""
        multiplier = self.get_multiplier()
        base_bonus = 5
        return int(base_bonus * (multiplier - 1))
    
    def get_total_combo_bonus(self) -> int:
        """获取总连击奖励分数"""
        return self.total_combo_bonus
    
    def is_timeout(self, current_time: Optional[int] = None) -> bool:
        """检查连击是否超时"""
        if self.last_eat_time == 0:
            return False
        
        if current_time is None:
            current_time = pygame.time.get_ticks()
        
        time_since_last = current_time - self.last_eat_time
        return time_since_last > self.COMBO_TIMEOUT
    
    def get_remaining_time(self, current_time: Optional[int] = None) -> int:
        """获取连击剩余时间（毫秒）"""
        if self.last_eat_time == 0:
            return 0
        
        if current_time is None:
            current_time = pygame.time.get_ticks()
        
        time_since_last = current_time - self.last_eat_time
        remaining = self.COMBO_TIMEOUT - time_since_last
        
        return max(0, remaining)
