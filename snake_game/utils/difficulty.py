"""
难度系统模块
"""
from enum import Enum, auto
from typing import Dict

class DifficultyLevel(Enum):
    EASY = auto()
    MEDIUM = auto()
    HARD = auto()

class DifficultySystem:
    """难度系统"""
    
    DIFFICULTY_CONFIG: Dict[str, Dict] = {
        'easy': {
            'name': '简单',
            'initial_fps': 8,
            'max_fps': 12,
            'score_value': 10,
            'obstacle_count': 0,
            'speed_increase_threshold': 100
        },
        'medium': {
            'name': '中等',
            'initial_fps': 10,
            'max_fps': 15,
            'score_value': 15,
            'obstacle_count': 5,
            'speed_increase_threshold': 80
        },
        'hard': {
            'name': '困难',
            'initial_fps': 12,
            'max_fps': 20,
            'score_value': 20,
            'obstacle_count': 10,
            'speed_increase_threshold': 60
        }
    }
    
    def __init__(self):
        self.current_difficulty = 'easy'
        self.current_fps = self.DIFFICULTY_CONFIG['easy']['initial_fps']
        self.speed_multiplier = 1.0
    
    def set_difficulty(self, difficulty: str) -> None:
        """设置难度级别"""
        if difficulty in self.DIFFICULTY_CONFIG:
            self.current_difficulty = difficulty
            config = self.DIFFICULTY_CONFIG[difficulty]
            self.current_fps = config['initial_fps']
            self.speed_multiplier = 1.0
    
    def get_fps(self) -> int:
        """获取当前FPS"""
        return int(self.current_fps * self.speed_multiplier)
    
    def get_score_value(self) -> int:
        """获取基础分数值"""
        return self.DIFFICULTY_CONFIG[self.current_difficulty]['score_value']
    
    def get_obstacle_count(self) -> int:
        """获取障碍物数量"""
        return self.DIFFICULTY_CONFIG[self.current_difficulty]['obstacle_count']
    
    def increase_speed_if_needed(self, current_score: int) -> None:
        """根据分数增加速度"""
        config = self.DIFFICULTY_CONFIG[self.current_difficulty]
        threshold = config['speed_increase_threshold']
        max_fps = config['max_fps']
        
        speed_levels = current_score // threshold
        base_fps = config['initial_fps'] + speed_levels
        
        self.current_fps = min(base_fps, max_fps)
    
    def set_speed_multiplier(self, multiplier: float) -> None:
        """设置速度倍数（用于道具效果）"""
        self.speed_multiplier = max(0.5, min(2.0, multiplier))
    
    def get_speed_multiplier(self) -> float:
        """获取速度倍数"""
        return self.speed_multiplier
    
    def reset_speed_multiplier(self) -> None:
        """重置速度倍数"""
        self.speed_multiplier = 1.0
    
    def get_difficulty_name(self) -> str:
        """获取难度名称"""
        return self.DIFFICULTY_CONFIG[self.current_difficulty]['name']
    
    def get_available_difficulties(self) -> list:
        """获取可用的难度列表"""
        return list(self.DIFFICULTY_CONFIG.keys())
