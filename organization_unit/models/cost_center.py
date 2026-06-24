from django.db import models
from .base import BaseModel
from .branch import Branch

class CostCenter(BaseModel):
    cost_center_code = models.CharField(max_length=50, unique=True)
    cost_center_name = models.CharField(max_length=100)
    branch = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True)
    parent_cost_center = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True)
    manager = models.CharField(max_length=100)
    responsible_unit = models.CharField(max_length=50)

    class Meta:
        db_table = "org_cost_centers"
    def __str__(self):
        return self.cost_center_name