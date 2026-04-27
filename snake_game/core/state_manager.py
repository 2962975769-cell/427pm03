"""
游戏状态管理模块
"""
from enum import Enum
from typing import Optional, Callable, Dict

class StateManager:
    """游戏状态管理器"""
    
    def __init__(self):
        self.current_state = None
        self.previous_state = None
        self.state_callbacks: Dict[Enum, Dict[str, Callable]] = {}
    
    def set_state(self, state: Enum) -> None:
        """设置当前游戏状态"""
        self.previous_state = self.current_state
        self.current_state = state
        
        self._trigger_callbacks('on_enter', state)
        
        if self.previous_state:
            self._trigger_callbacks('on_exit', self.previous_state)
    
    def get_current_state(self) -> Optional[Enum]:
        """获取当前游戏状态"""
        return self.current_state
    
    def get_previous_state(self) -> Optional[Enum]:
        """获取前一个游戏状态"""
        return self.previous_state
    
    def register_callback(self, state: Enum, callback_type: str, callback: Callable) -> None:
        """注册状态回调函数"""
        if state not in self.state_callbacks:
            self.state_callbacks[state] = {}
        self.state_callbacks[state][callback_type] = callback
    
    def _trigger_callbacks(self, callback_type: str, state: Enum) -> None:
        """触发状态回调"""
        if state in self.state_callbacks:
            callbacks = self.state_callbacks[state]
            if callback_type in callbacks:
                callbacks[callback_type]()
    
    def is_state(self, state: Enum) -> bool:
        """检查当前是否为指定状态"""
        return self.current_state == state
