from django.db import models
from .base import BaseModel
from .sbu import SBU
from .branch import Branch

class ProfitCenter(BaseModel):
    profit_center_code = models.CharField(max_length=50, unique=True)
    profit_center_name = models.CharField(max_length=100)
    sbu = models.ForeignKey(SBU, on_delete=models.SET_NULL, null=True)
    branch = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True)
    parent_profit_center = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True)
    responsible_unit = models.CharField(max_length=100)
    manager = models.CharField(max_length=100)
    is_effective_from = models.DateTimeField(blank=True, null=True)
    is_effective_to = models.DateTimeField(blank=True, null=True)
    
    class Meta:
        db_table = 'org_profit_centers'

    def __str__(self):
        return self.profit_center_name