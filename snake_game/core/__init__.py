"""
核心模块 - 包含游戏循环和状态管理
"""
from snake_game.core.game_loop import GameLoop, GameState
from snake_game.core.state_manager import StateManager

__all__ = ['GameLoop', 'GameState', 'StateManager']
