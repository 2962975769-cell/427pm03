"""
分数管理与历史数据持久化模块
"""
import json
import os
import logging
from datetime import datetime
from typing import List, Dict, Any, Optional

logger = logging.getLogger(__name__)

class ScoreManager:
    """分数管理器"""
    
    SCORE_FILE = "snake_scores.json"
    MAX_HIGH_SCORES = 10
    VALID_DIFFICULTIES = {'easy', 'medium', 'hard'}
    
    def __init__(self, data_dir: str = None):
        if data_dir is None:
            data_dir = os.path.dirname(os.path.abspath(__file__))
            data_dir = os.path.join(os.path.dirname(data_dir), "data")
        
        self.data_dir = data_dir
        self.score_file_path = os.path.join(data_dir, self.SCORE_FILE)
        
        self._ensure_data_dir()
        self.scores: List[Dict[str, Any]] = self._load_scores()
    
    def _ensure_data_dir(self) -> None:
        """确保数据目录存在"""
        try:
            if not os.path.exists(self.data_dir):
                os.makedirs(self.data_dir, exist_ok=True)
        except (OSError, IOError) as e:
            logger.warning(f"无法创建数据目录: {e}")
    
    def _validate_score_data(self, score_data: Dict[str, Any]) -> bool:
        """验证分数数据格式是否有效
        
        Returns:
            bool: 数据是否有效
        """
        if not isinstance(score_data, dict):
            return False
        
        if 'score' not in score_data:
            return False
        
        score = score_data.get('score')
        if not isinstance(score, (int, float)) or score <= 0:
            return False
        
        difficulty = score_data.get('difficulty', 'easy')
        if difficulty not in self.VALID_DIFFICULTIES:
            return False
        
        return True
    
    def _load_scores(self) -> List[Dict[str, Any]]:
        """从文件加载分数"""
        if not os.path.exists(self.score_file_path):
            return []
        
        try:
            with open(self.score_file_path, 'r', encoding='utf-8') as f:
                try:
                    data = json.load(f)
                except json.JSONDecodeError as e:
                    logger.warning(f"分数文件格式错误: {e}")
                    return []
                
                if not isinstance(data, list):
                    logger.warning("分数文件格式不是列表")
                    return []
                
                valid_scores = []
                for item in data:
                    if self._validate_score_data(item):
                        item['score'] = int(item['score'])
                        valid_scores.append(item)
                
                valid_scores.sort(key=lambda x: x['score'], reverse=True)
                
                return valid_scores[:self.MAX_HIGH_SCORES]
                
        except IOError as e:
            logger.error(f"读取分数文件时出错: {e}")
            return []
        except Exception as e:
            logger.error(f"加载分数时发生未知错误: {e}")
            return []
    
    def _save_scores(self) -> bool:
        """保存分数到文件
        
        Returns:
            bool: 是否成功保存
        """
        try:
            self._ensure_data_dir()
            
            with open(self.score_file_path, 'w', encoding='utf-8') as f:
                json.dump(self.scores, f, ensure_ascii=False, indent=2)
            
            return True
            
        except IOError as e:
            logger.error(f"保存分数文件时出错: {e}")
            return False
        except Exception as e:
            logger.error(f"保存分数时发生未知错误: {e}")
            return False
    
    def save_score(self, score: int, difficulty: str = 'easy') -> bool:
        """保存分数
        
        Args:
            score: 分数值
            difficulty: 难度级别
            
        Returns:
            bool: 是否进入了最高分榜
        """
        if score <= 0:
            return False
        
        if difficulty not in self.VALID_DIFFICULTIES:
            difficulty = 'easy'
        
        will_enter = self.is_high_score(score)
        
        score_data = {
            'score': score,
            'difficulty': difficulty,
            'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'timestamp': datetime.now().timestamp()
        }
        
        self.scores.append(score_data)
        
        self.scores.sort(key=lambda x: x['score'], reverse=True)
        
        if len(self.scores) > self.MAX_HIGH_SCORES:
            self.scores = self.scores[:self.MAX_HIGH_SCORES]
        
        save_success = self._save_scores()
        
        if not save_success:
            logger.warning("分数保存失败，但已保留在内存中")
        
        if will_enter:
            return score_data in self.scores
        
        return False
    
    def get_high_scores(self, limit: int = None) -> List[Dict[str, Any]]:
        """获取最高分列表
        
        Args:
            limit: 返回的最大数量，如果为None则返回全部
            
        Returns:
            分数列表的副本
        """
        scores_copy = [s.copy() for s in self.scores]
        
        if limit is None:
            return scores_copy
        
        return scores_copy[:limit]
    
    def get_high_score(self) -> int:
        """获取最高分数
        
        Returns:
            最高分数，如果没有记录则返回0
        """
        if not self.scores:
            return 0
        
        return self.scores[0]['score']
    
    def get_scores_by_difficulty(self, difficulty: str) -> List[Dict[str, Any]]:
        """按难度获取分数
        
        Args:
            difficulty: 难度级别
            
        Returns:
            该难度的分数列表
        """
        if difficulty not in self.VALID_DIFFICULTIES:
            return []
        
        return [s.copy() for s in self.scores if s.get('difficulty') == difficulty]
    
    def clear_scores(self) -> bool:
        """清除所有分数
        
        Returns:
            bool: 是否成功清除
        """
        self.scores = []
        return self._save_scores()
    
    def is_high_score(self, score: int) -> bool:
        """检查分数是否能进入最高分榜
        
        Args:
            score: 要检查的分数
            
        Returns:
            bool: 是否能进入最高分榜
        """
        if score <= 0:
            return False
        
        if len(self.scores) < self.MAX_HIGH_SCORES:
            return True
        
        if not self.scores:
            return True
        
        return score > self.scores[-1]['score']
    
    def get_score_position(self, score: int) -> Optional[int]:
        """获取分数在最高分榜中的位置（从1开始）
        
        Args:
            score: 要检查的分数
            
        Returns:
            位置（从1开始），如果不能进入榜单则返回None
        """
        if score <= 0:
            return None
        
        for i, score_data in enumerate(self.scores):
            if score > score_data['score']:
                return i + 1
        
        if len(self.scores) < self.MAX_HIGH_SCORES:
            return len(self.scores) + 1
        
        return None
    
    def get_total_plays(self) -> int:
        """获取总游戏次数
        
        Returns:
            总游戏次数
        """
        return len(self.scores)
    
    def get_average_score(self) -> float:
        """获取平均分数
        
        Returns:
            平均分数，如果没有记录则返回0.0
        """
        if not self.scores:
            return 0.0
        
        total = sum(s['score'] for s in self.scores)
        return total / len(self.scores)
    
    def get_score_file_path(self) -> str:
        """获取分数文件路径
        
        Returns:
            分数文件的完整路径
        """
        return self.score_file_path
