"""
实体管理器模块
"""
from typing import List, Dict, Type, Optional
from abc import ABC, abstractmethod

class Entity(ABC):
    """实体基类"""
    
    @abstractmethod
    def update(self) -> None:
        """更新实体状态"""
        pass
    
    @abstractmethod
    def get_position(self) -> tuple:
        """获取实体位置"""
        pass

class EntityManager:
    """实体管理器"""
    
    def __init__(self):
        self.entities: List[Entity] = []
        self.entities_by_type: Dict[Type[Entity], List[Entity]] = {}
    
    def add_entity(self, entity: Entity) -> None:
        """添加实体"""
        self.entities.append(entity)
        
        entity_type = type(entity)
        if entity_type not in self.entities_by_type:
            self.entities_by_type[entity_type] = []
        self.entities_by_type[entity_type].append(entity)
    
    def remove_entity(self, entity: Entity) -> None:
        """移除实体"""
        if entity in self.entities:
            self.entities.remove(entity)
        
        entity_type = type(entity)
        if entity_type in self.entities_by_type:
            if entity in self.entities_by_type[entity_type]:
                self.entities_by_type[entity_type].remove(entity)
    
    def update_all(self) -> None:
        """更新所有实体"""
        for entity in self.entities:
            entity.update()
    
    def get_entities_by_type(self, entity_type: Type[Entity]) -> List[Entity]:
        """根据类型获取实体"""
        return self.entities_by_type.get(entity_type, [])
    
    def get_all_entities(self) -> List[Entity]:
        """获取所有实体"""
        return self.entities.copy()
    
    def clear(self) -> None:
        """清除所有实体"""
        self.entities.clear()
        self.entities_by_type.clear()
    
    def get_entity_count(self) -> int:
        """获取实体数量"""
        return len(self.entities)
