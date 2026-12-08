"""
# Definition for Employee.
class Employee:
    def __init__(self, id: int, importance: int, subordinates: List[int]):
        self.id = id
        self.importance = importance
        self.subordinates = subordinates
"""

class Solution:
    def getImportance(self, employees: List['Employee'], id: int) -> int:
        res = 0

        for emp in employees:
            if emp.id == id:
                res += emp.importance

                for sub_id in emp.subordinates:
                    res += self.getImportance(employees, sub_id)
            
        return res