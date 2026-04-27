"""
贪吃蛇游戏主入口
"""
import pygame
from snake_game.core.game_loop import GameLoop
from snake_game.ui.renderer import Renderer
from snake_game.utils.difficulty import DifficultyLevel
from snake_game.utils.score_manager import ScoreManager

def main():
    """游戏主函数"""
    pygame.init()
    
    renderer = Renderer()
    score_manager = ScoreManager()
    
    game = GameLoop(renderer, score_manager)
    
    try:
        game.run()
    finally:
        pygame.quit()

if __name__ == "__main__":
    main()
