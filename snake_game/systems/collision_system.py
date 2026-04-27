"""
碰撞检测系统模块
"""
from typing import List, Tuple, Any

class CollisionSystem:
    """碰撞检测系统"""
    
    @staticmethod
    def check_position_collision(pos1: Tuple[int, int], pos2: Tuple[int, int]) -> bool:
        """检查两个位置是否碰撞"""
        return pos1[0] == pos2[0] and pos1[1] == pos2[1]
    
    @staticmethod
    def check_boundary_collision(position: Tuple[int, int], 
                                   grid_width: int, 
                                   grid_height: int) -> bool:
        """检查是否碰到边界"""
        x, y = position
        return x < 0 or x >= grid_width or y < 0 or y >= grid_height
    
    @staticmethod
    def check_self_collision(body: List[Tuple[int, int]]) -> bool:
        """检查是否碰到自己的身体"""
        if len(body) < 2:
            return False
        
        head = body[0]
        return head in body[1:]
    
    @staticmethod
    def check_entity_collision(entity1_position: Tuple[int, int], 
                                entity2_position: Tuple[int, int]) -> bool:
        """检查两个实体是否碰撞"""
        return CollisionSystem.check_position_collision(entity1_position, entity2_position)
    
    @staticmethod
    def check_entity_list_collision(entity_position: Tuple[int, int], 
                                     entity_list: List[Any]) -> Tuple[bool, Any]:
        """检查实体是否与列表中的任何实体碰撞
        
        Returns:
            (是否碰撞, 碰撞的实体)
        """
        for entity in entity_list:
            if hasattr(entity, 'position'):
                if CollisionSystem.check_position_collision(entity_position, entity.position):
                    return (True, entity)
            elif hasattr(entity, 'get_position'):
                if CollisionSystem.check_position_collision(entity_position, entity.get_position()):
                    return (True, entity)
        
        return (False, None)
    
    @staticmethod
    def wrap_around(position: Tuple[int, int], 
                    grid_width: int, 
                    grid_height: int) -> Tuple[int, int]:
        """穿墙模式下的位置包装（从一边出去从另一边进来）"""
        x, y = position
        
        if x < 0:
            x = grid_width - 1
        elif x >= grid_width:
            x = 0
        
        if y < 0:
            y = grid_height - 1
        elif y >= grid_height:
            y = 0
        
        return (x, y)
    
    @staticmethod
    def check_rect_collision(rect1: Tuple[int, int, int, int], 
                              rect2: Tuple[int, int, int, int]) -> bool:
        """检查两个矩形是否碰撞（用于更复杂的碰撞检测）
        
        rect格式: (x, y, width, height)
        """
        x1, y1, w1, h1 = rect1
        x2, y2, w2, h2 = rect2
        
        return (x1 < x2 + w2 and
                x1 + w1 > x2 and
                y1 < y2 + h2 and
                y1 + h1 > y2)
