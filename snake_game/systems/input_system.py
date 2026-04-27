"""
输入处理系统模块
"""
import pygame
from typing import Optional
from snake_game.entities.snake import Direction

class InputSystem:
    """输入处理系统"""
    
    KEY_MAPPINGS = {
        pygame.K_UP: Direction.UP,
        pygame.K_DOWN: Direction.DOWN,
        pygame.K_LEFT: Direction.LEFT,
        pygame.K_RIGHT: Direction.RIGHT,
        pygame.K_w: Direction.UP,
        pygame.K_s: Direction.DOWN,
        pygame.K_a: Direction.LEFT,
        pygame.K_d: Direction.RIGHT
    }
    
    def __init__(self):
        self.last_direction = None
        self.queued_direction = None
        self.input_buffer_size = 2
        self.input_buffer = []
    
    def get_direction(self, key: int) -> Optional[Direction]:
        """根据按键获取方向"""
        direction = self.KEY_MAPPINGS.get(key)
        
        if direction:
            self.queued_direction = direction
            self._add_to_buffer(direction)
        
        return direction
    
    def _add_to_buffer(self, direction: Direction) -> None:
        """添加方向到输入缓冲区"""
        self.input_buffer.append(direction)
        
        if len(self.input_buffer) > self.input_buffer_size:
            self.input_buffer.pop(0)
    
    def get_buffered_direction(self) -> Optional[Direction]:
        """从缓冲区获取下一个方向"""
        if self.input_buffer:
            return self.input_buffer.pop(0)
        return None
    
    def has_buffered_input(self) -> bool:
        """检查是否有缓冲的输入"""
        return len(self.input_buffer) > 0
    
    def clear_buffer(self) -> None:
        """清空输入缓冲区"""
        self.input_buffer.clear()
    
    def is_direction_key(self, key: int) -> bool:
        """检查按键是否为方向键"""
        return key in self.KEY_MAPPINGS
    
    def get_all_direction_keys(self) -> list:
        """获取所有方向键"""
        return list(self.KEY_MAPPINGS.keys())
    
    def process_events(self, events: list) -> Optional[Direction]:
        """处理事件列表，返回最后一个有效方向"""
        last_direction = None
        
        for event in events:
            if event.type == pygame.KEYDOWN:
                direction = self.get_direction(event.key)
                if direction:
                    last_direction = direction
        
        return last_direction
    
    def reset(self) -> None:
        """重置输入系统状态"""
        self.last_direction = None
        self.queued_direction = None
        self.clear_buffer()
