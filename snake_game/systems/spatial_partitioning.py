"""
空间分区优化模块
使用网格空间分区来优化碰撞检测性能
"""
from typing import Dict, List, Tuple, Any, Set
from collections import defaultdict

class SpatialPartitioning:
    """空间分区系统"""
    
    def __init__(self, cell_size: int = 1):
        self.cell_size = cell_size
        self.grid: Dict[Tuple[int, int], Set[str]] = defaultdict(set)
        self.entities: Dict[str, List[Any]] = defaultdict(list)
    
    def clear(self) -> None:
        """清空网格"""
        self.grid.clear()
        self.entities.clear()
    
    def insert(self, position: Tuple[int, int], entity_type: str, entity: Any = None) -> None:
        """插入实体到网格"""
        cell_x = position[0] // self.cell_size
        cell_y = position[1] // self.cell_size
        cell_key = (cell_x, cell_y)
        
        self.grid[cell_key].add(entity_type)
        
        if entity is not None:
            self.entities[entity_type].append(entity)
    
    def query(self, position: Tuple[int, int], entity_type: str = None) -> List[str]:
        """查询指定位置附近的实体类型"""
        cell_x = position[0] // self.cell_size
        cell_y = position[1] // self.cell_size
        
        nearby_types = set()
        
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                cell_key = (cell_x + dx, cell_y + dy)
                if cell_key in self.grid:
                    if entity_type:
                        if entity_type in self.grid[cell_key]:
                            nearby_types.add(entity_type)
                    else:
                        nearby_types.update(self.grid[cell_key])
        
        return list(nearby_types)
    
    def get_nearby_entities(self, position: Tuple[int, int], entity_type: str) -> List[Any]:
        """获取指定位置附近的特定类型实体"""
        return self.entities.get(entity_type, [])
    
    def has_entity_in_cell(self, position: Tuple[int, int], entity_type: str) -> bool:
        """检查指定格子是否有特定类型的实体"""
        cell_x = position[0] // self.cell_size
        cell_y = position[1] // self.cell_size
        cell_key = (cell_x, cell_y)
        
        return entity_type in self.grid.get(cell_key, set())
    
    def get_all_entity_types(self) -> Set[str]:
        """获取所有实体类型"""
        all_types = set()
        for types_set in self.grid.values():
            all_types.update(types_set)
        return all_types
    
    def get_cell_count(self) -> int:
        """获取已占用的格子数量"""
        return len(self.grid)
    
    def get_entity_count_by_type(self, entity_type: str) -> int:
        """获取特定类型实体的数量"""
        return len(self.entities.get(entity_type, []))
    
    def remove(self, position: Tuple[int, int], entity_type: str) -> None:
        """从网格中移除实体"""
        cell_x = position[0] // self.cell_size
        cell_y = position[1] // self.cell_size
        cell_key = (cell_x, cell_y)
        
        if cell_key in self.grid:
            if entity_type in self.grid[cell_key]:
                self.grid[cell_key].remove(entity_type)
                if not self.grid[cell_key]:
                    del self.grid[cell_key]
        
        if entity_type in self.entities:
            self.entities[entity_type] = [
                e for e in self.entities[entity_type]
                if not (hasattr(e, 'position') and e.position == position)
            ]
