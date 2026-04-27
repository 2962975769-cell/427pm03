"""
分数管理与历史数据持久化模块
"""
import json
import os
from datetime import datetime
from typing import List, Dict, Any, Optional

class ScoreManager:
    """分数管理器"""
    
    SCORE_FILE = "snake_scores.json"
    MAX_HIGH_SCORES = 10
    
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
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
    
    def _load_scores(self) -> List[Dict[str, Any]]:
        """从文件加载分数"""
        if not os.path.exists(self.score_file_path):
            return []
        
        try:
            with open(self.score_file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                if isinstance(data, list):
                    return data
                return []
        except (json.JSONDecodeError, IOError):
            return []
    
    def _save_scores(self) -> None:
        """保存分数到文件"""
        try:
            with open(self.score_file_path, 'w', encoding='utf-8') as f:
                json.dump(self.scores, f, ensure_ascii=False, indent=2)
        except IOError:
            pass
    
    def save_score(self, score: int, difficulty: str = 'easy') -> bool:
        """保存分数
        
        Returns:
            bool: 是否进入了最高分榜
        """
        if score <= 0:
            return False
        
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
        
        self._save_scores()
        
        return score_data in self.scores
    
    def get_high_scores(self, limit: int = None) -> List[Dict[str, Any]]:
        """获取最高分列表
        
        Args:
            limit: 返回的最大数量，如果为None则返回全部
        """
        if limit is None:
            return self.scores.copy()
        
        return self.scores[:limit]
    
    def get_high_score(self) -> int:
        """获取最高分数"""
        if not self.scores:
            return 0
        
        return self.scores[0]['score']
    
    def get_scores_by_difficulty(self, difficulty: str) -> List[Dict[str, Any]]:
        """按难度获取分数"""
        return [s for s in self.scores if s.get('difficulty') == difficulty]
    
    def clear_scores(self) -> None:
        """清除所有分数"""
        self.scores = []
        self._save_scores()
    
    def is_high_score(self, score: int) -> bool:
        """检查分数是否能进入最高分榜"""
        if score <= 0:
            return False
        
        if len(self.scores) < self.MAX_HIGH_SCORES:
            return True
        
        if not self.scores:
            return True
        
        return score > self.scores[-1]['score']
    
    def get_score_position(self, score: int) -> Optional[int]:
        """获取分数在最高分榜中的位置（从1开始）"""
        if score <= 0:
            return None
        
        for i, score_data in enumerate(self.scores):
            if score > score_data['score']:
                return i + 1
        
        if len(self.scores) < self.MAX_HIGH_SCORES:
            return len(self.scores) + 1
        
        return None
    
    def get_total_plays(self) -> int:
        """获取总游戏次数"""
        return len(self.scores)
    
    def get_average_score(self) -> float:
        """获取平均分数"""
        if not self.scores:
            return 0.0
        
        total = sum(s['score'] for s in self.scores)
        return total / len(self.scores)
