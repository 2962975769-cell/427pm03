"""
蛇实体模块
"""
from enum import Enum, auto
from typing import List, Tuple, Optional
import random

class Direction(Enum):
    UP = auto()
    DOWN = auto()
    LEFT = auto()
    RIGHT = auto()

class Snake:
    """蛇类"""
    
    INITIAL_LENGTH = 3
    INITIAL_POSITION = (10, 10)
    INITIAL_DIRECTION = Direction.RIGHT
    
    def __init__(self):
        self.body: List[Tuple[int, int]] = []
        self.direction = self.INITIAL_DIRECTION
        self.next_direction = self.INITIAL_DIRECTION
        self.grow_pending = 0
        self.speed_multiplier = 1.0
        
        self.reset()
    
    def reset(self) -> None:
        """重置蛇的状态"""
        self.body = []
        x, y = self.INITIAL_POSITION
        
        for i in range(self.INITIAL_LENGTH):
            if self.INITIAL_DIRECTION == Direction.RIGHT:
                self.body.append((x - i, y))
            elif self.INITIAL_DIRECTION == Direction.LEFT:
                self.body.append((x + i, y))
            elif self.INITIAL_DIRECTION == Direction.UP:
                self.body.append((x, y + i))
            elif self.INITIAL_DIRECTION == Direction.DOWN:
                self.body.append((x, y - i))
        
        self.direction = self.INITIAL_DIRECTION
        self.next_direction = self.INITIAL_DIRECTION
        self.grow_pending = 0
        self.speed_multiplier = 1.0
    
    def get_head_position(self) -> Optional[Tuple[int, int]]:
        """获取蛇头位置"""
        if not self.body:
            return None
        return self.body[0]
    
    def get_tail_position(self) -> Optional[Tuple[int, int]]:
        """获取蛇尾位置"""
        if not self.body:
            return None
        return self.body[-1]
    
    def get_position(self) -> Optional[Tuple[int, int]]:
        """统一接口：获取位置（蛇头位置）"""
        return self.get_head_position()
    
    def change_direction(self, new_direction: Direction) -> None:
        """改变移动方向（防止180度转向）"""
        if self._is_valid_direction_change(new_direction):
            self.next_direction = new_direction
    
    def _is_valid_direction_change(self, new_direction: Direction) -> bool:
        """检查方向改变是否有效"""
        invalid_pairs = {
            (Direction.UP, Direction.DOWN),
            (Direction.DOWN, Direction.UP),
            (Direction.LEFT, Direction.RIGHT),
            (Direction.RIGHT, Direction.LEFT)
        }
        return (self.direction, new_direction) not in invalid_pairs
    
    def update(self, is_slowing: bool = False) -> None:
        """更新蛇的位置"""
        if not self.body:
            return
        
        self.direction = self.next_direction
        
        head = self.get_head_position()
        if head is None:
            return
        
        head_x, head_y = head
        
        if self.direction == Direction.UP:
            new_head = (head_x, head_y - 1)
        elif self.direction == Direction.DOWN:
            new_head = (head_x, head_y + 1)
        elif self.direction == Direction.LEFT:
            new_head = (head_x - 1, head_y)
        elif self.direction == Direction.RIGHT:
            new_head = (head_x + 1, head_y)
        else:
            return
        
        self.body.insert(0, new_head)
        
        if self.grow_pending > 0:
            self.grow_pending -= 1
        else:
            self.body.pop()
    
    def grow(self) -> None:
        """蛇身增长"""
        self.grow_pending += 1
    
    def get_length(self) -> int:
        """获取蛇的长度"""
        return len(self.body)
    
    def set_speed_multiplier(self, multiplier: float) -> None:
        """设置速度倍数"""
        self.speed_multiplier = max(0.5, min(2.0, multiplier))
    
    def get_speed_multiplier(self) -> float:
        """获取速度倍数"""
        return self.speed_multiplier
