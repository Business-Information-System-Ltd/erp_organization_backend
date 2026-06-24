

from django.db import models
from .base import BaseModel
from .country import Country
from .legal_entity_profile import LegalEntityProfile  

class Branch(BaseModel):
    branch_code = models.CharField(max_length=50, unique=True)
    branch_name = models.CharField(max_length=100)
    country = models.ForeignKey(Country, on_delete=models.PROTECT)
    legal_entity = models.ForeignKey(
        LegalEntityProfile, 
        on_delete=models.PROTECT, 
        related_name='branches',
        null=True,  
        blank=True
    )
    region = models.CharField(max_length=50, blank=True, null=True)
    zone = models.CharField(max_length=50, blank=True, null=True)
    branch_manager = models.CharField(max_length=100, blank=True, null=True)
    city = models.CharField(max_length=50, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)

    default_cost_center = models.ForeignKey(
        'CostCenter', on_delete=models.SET_NULL, null=True, blank=True,
        related_name='default_branch'
    )
    default_profit_center = models.ForeignKey(
        'ProfitCenter', on_delete=models.SET_NULL, null=True, blank=True,
        related_name='default_branch'
    )

    class Meta:
        db_table = "org_branches"

    def __str__(self):
        return self.branch_name