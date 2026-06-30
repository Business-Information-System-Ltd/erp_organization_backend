
from django.db import models
from .base import BaseModel
from .branch import Branch
from .department import Department
from .legal_entity_profile import LegalEntityProfile

class Custodian(BaseModel):
    custodian_id = models.CharField(max_length=50, unique=True)
    custodian_name = models.CharField(max_length=100)
    custodian_type = models.CharField(max_length=50, choices=[('EMPLOYEE', 'EMPLOYEE'), ('DEPARTMENT', 'DEPARTMENT'), ('BRANCH', 'BRANCH'), ('EXTERNAL_PARTY', 'EXTERNAL_PARTY')])
    branch = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True)
    legal_entity = models.ForeignKey(LegalEntityProfile, on_delete=models.SET_NULL, null=True)
    department = models.ForeignKey('Department', on_delete=models.SET_NULL, null=True)
    is_effective_from = models.DateField( null=True,blank=True)
    is_effective_to = models.DateField(null=True,blank=True)
    
    class Meta:
        db_table = 'custodians'
       
        ordering = ['custodian_name']
        indexes = [
            models.Index(fields=['custodian_id', 'custodian_name']),
            models.Index(fields=['custodian_type', 'is_active']),
            models.Index(fields=['branch', 'legal_entity']),
        ]
        unique_together = [
            ['custodian_id', 'legal_entity'],

        ]

    
    def __str__(self):
        return f"{self.custodian_id} - {self.custodian_name}"