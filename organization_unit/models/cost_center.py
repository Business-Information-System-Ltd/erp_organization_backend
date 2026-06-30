from django.db import models
from .base import BaseModel
from .branch import Branch
from .legal_entity_profile import LegalEntityProfile

class CostCenter(BaseModel):
    cost_center_code = models.CharField(max_length=50, unique=True)
    cost_center_name = models.CharField(max_length=100)
    
    branch = models.ForeignKey(
        Branch,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='cost_center_list'
    )
    parent_cost_center = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='children'
    )
    legal_entity = models.ForeignKey(
        LegalEntityProfile,
        on_delete=models.PROTECT,
        related_name='cost_centers',
        null=True,
        blank=True
    )
    manager = models.CharField(max_length=100)
    responsible_unit = models.CharField(max_length=50)
    responsible_unit_type = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )
    is_effective_from = models.DateTimeField(blank=True, null=True)
    is_effective_to = models.DateTimeField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'org_cost_centers'
        ordering = ['cost_center_code']
    
    def __str__(self):
        return f"{self.cost_center_code} - {self.cost_center_name}"