from django.db import models
from .base import BaseModel
from .branch import Branch
from .legal_entity_profile import LegalEntityProfile


class Warehouse(BaseModel):
    warehouse_code = models.CharField(max_length=50, unique=True)
    warehouse_name = models.CharField(max_length=100)
    warehouse_type = models.CharField(
        max_length=50, 
        choices=[
            ('IT-ASSET-STORE', 'IT-ASSET-STORE'), 
            ('RECORD-STORAGE', 'RECORD-STORAGE'), 
            ('BANK-CASH-VAULT', 'BANK-CASH-VAULT')
        ]
    )
    branch = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True)
    legal_entity = models.ForeignKey(LegalEntityProfile, on_delete=models.SET_NULL, null=True)
    is_active = models.BooleanField(default=True)
    is_effective_from = models.DateTimeField(blank=True, null=True)
    is_effective_to = models.DateTimeField(blank=True, null=True)
    
    class Meta:
        db_table = 'org_warehouses'  
        
        ordering = ['warehouse_name']
        indexes = [
            models.Index(fields=['warehouse_code', 'warehouse_name']),
            models.Index(fields=['warehouse_type', 'is_active']),
            models.Index(fields=['branch', 'legal_entity']),
        ]
        unique_together = [
            ['warehouse_code', 'legal_entity'],
        ]
    
    def __str__(self):
        return f"{self.warehouse_code} - {self.warehouse_name}"