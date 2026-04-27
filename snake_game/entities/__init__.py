"""
实体模块 - 包含游戏中的各种实体（蛇、食物、障碍物、道具等）
"""
from snake_game.entities.snake import Snake, Direction
from snake_game.entities.food import Food
from snake_game.entities.obstacle import Obstacle, ObstacleManager
from snake_game.entities.powerup import PowerUp, PowerUpType, PowerUpManager
from snake_game.entities.entity_manager import EntityManager

__all__ = [
    'Snake', 'Direction', 'Food', 'Obstacle', 'ObstacleManager',
    'PowerUp', 'PowerUpType', 'PowerUpManager', 'EntityManager'
]
