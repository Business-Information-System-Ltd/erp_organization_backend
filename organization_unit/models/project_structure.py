from django.db import models
from .base import BaseModel
from .legal_entity_profile import LegalEntityProfile

class ProjectStructure(BaseModel):
    project_code = models.CharField(max_length=50, unique=True)
    project_name = models.CharField(max_length=100)
    project_type = models.CharField(max_length=50)
    legal_entity = models.ForeignKey(
        LegalEntityProfile, 
        on_delete=models.CASCADE,
        related_name='projects',
        null=True,     
        blank=True 
    )
    sbu = models.CharField(
        max_length=100,
        null=True,     
        blank=True 
    )
    project_manager = models.CharField(max_length=100)
    start_date = models.DateTimeField()
    end_date = models.DateTimeField(blank=True, null=True)
    cost_collecting = models.BooleanField(default=False)
    profit_reporting = models.BooleanField(default=False)
    asset_assignable = models.BooleanField(default=False)
    cobs_enable = models.BooleanField(default=False)
    status = models.CharField(
        max_length=20,
        default='Planned'
    )
    
   
    is_effective_from = models.DateTimeField(blank=True, null=True)
    is_effective_to = models.DateTimeField(blank=True, null=True)
    
    class Meta:
        db_table = 'org_project_structures'
        ordering = ['project_code']
    
    def __str__(self):
        return f"{self.project_code} - {self.project_name}"