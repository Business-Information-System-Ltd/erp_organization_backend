from django.db import models
from .base import BaseModel

class Branch(BaseModel):
    class BranchType(models.TextChoices):
        HEAD_OFFICE = 'Head office', 'Head Office'
        HEAD_OFFICE_1 = 'Head office 1', 'Head Office 1'
    
    class Flag(models.TextChoices):
        FLAG_1 = 'Flag 1', 'Flag 1'
        FLAG_2 = 'Flag 2', 'Flag 2'
    
    branch_code = models.CharField(max_length=50, unique=True, db_index=True)
    branch_name = models.CharField(max_length=100, db_index=True)
    legal_entity = models.ForeignKey('LegalEntityProfile', on_delete=models.SET_NULL, null=True, related_name='branches', db_index=True)
    region = models.CharField(max_length=50, blank=True, null=True)
    zone = models.CharField(max_length=50, blank=True, null=True)
    country = models.ForeignKey('Country', on_delete=models.SET_NULL, null=True, related_name='branches', db_index=True)
    city = models.CharField(max_length=50, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    branch_manager = models.CharField(max_length=100, blank=True, null=True)
    

    departments = models.IntegerField(default=0)
    cost_centers = models.IntegerField(default=0)
    physical_locations = models.IntegerField(default=0)
    ATM_Locations = models.IntegerField(default=0)
    
    branch_type = models.CharField(max_length=50, choices=BranchType.choices, default=BranchType.HEAD_OFFICE, db_index=True)
    default_cost_center = models.ForeignKey('CostCenter', on_delete=models.SET_NULL, null=True, blank=True, related_name='default_branches', db_index=True)
    default_profit_center = models.ForeignKey('ProfitCenter', on_delete=models.SET_NULL, null=True, blank=True, related_name='default_branches', db_index=True)
    flags = models.CharField(max_length=20, choices=Flag.choices, blank=True, null=True)
    is_active = models.BooleanField(default=True, db_index=True)
    effective_from = models.DateField(null=True, blank=True)
    effective_to = models.DateField(null=True, blank=True)
    is_effective_from = models.DateTimeField(blank=True, null=True)
    is_effective_to = models.DateTimeField(blank=True, null=True)
    
    class Meta:
        db_table = 'org_branches'
        ordering = ['branch_name']
        indexes = [
            models.Index(fields=['branch_code', 'branch_name']),
            models.Index(fields=['legal_entity', 'is_active']),
            models.Index(fields=['branch_type', 'is_active']),
        ]
        unique_together = [['branch_code', 'legal_entity']]
    
    def __str__(self):
        return f"{self.branch_code} - {self.branch_name}"