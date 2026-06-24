from django.db import models
from .base import BaseModel
from .branch import Branch
from .cost_center import CostCenter
from .profit_center import ProfitCenter

class Department(BaseModel):
    dept_code = models.CharField(max_length=50, unique=True)
    dept_name = models.CharField(max_length=100)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
    parent_department = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True)
    dept_head = models.CharField(max_length=100)
    default_cost_center = models.ForeignKey(CostCenter, on_delete=models.SET_NULL, null=True)
    default_profit_center = models.ForeignKey(ProfitCenter, on_delete=models.SET_NULL, null=True)
    
    class Meta:
        db_table = "org_departments"

    def __str__(self):
        return self.dept_name