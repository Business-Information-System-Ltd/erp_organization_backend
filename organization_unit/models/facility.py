from django.db import models
from .base import BaseModel
from .branch import Branch
from .legal_entity_profile import LegalEntityProfile

class Facility(BaseModel):
    """
    Facility model for managing facilities
    """
    facility_code = models.CharField(
        max_length=50,
        unique=True,
        db_index=True,
        null=True,     
        blank=True 
    )
    facility_name = models.CharField(
        max_length=100,
        db_index=True,
    )
    facility_type = models.CharField(
        max_length=50,
        blank=True,
        null=True,
    )
    
    # Relationships
    branch = models.ForeignKey(
        Branch,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='facilities'
    )
    legal_entity = models.ForeignKey(
        LegalEntityProfile,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='facilities'
    )
    
    # Inventory
    is_inventory = models.BooleanField(default=False)
    
    # Status & Dates
    is_active = models.BooleanField(default=True, db_index=True)
    is_effective_from = models.DateTimeField(blank=True, null=True)
    is_effective_to = models.DateTimeField(blank=True, null=True)
    
    class Meta:
        db_table = 'org_facilities'
        ordering = ['facility_code']
        indexes = [
            models.Index(fields=['facility_code', 'facility_name']),
            models.Index(fields=['branch', 'is_active']),
            models.Index(fields=['legal_entity', 'is_active']),
        ]
    
    def __str__(self):
        return f"{self.facility_code} - {self.facility_name}"