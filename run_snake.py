#!/usr/bin/env python3
"""
贪吃蛇游戏主入口
运行方式: python run_snake.py
"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from snake_game.main import main

if __name__ == "__main__":
    main()
