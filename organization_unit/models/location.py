from django.db import models
from .base import BaseModel

class Location(BaseModel):
    
    class Category(models.TextChoices):
        EXTERNAL_SITE = 'External Site', 'External Site'
        IT_FACILITY = 'IT Facility', 'IT Facility'
        SECURE_AREA = 'Secure Area', 'Secure Area'
        INTERNAL_AREA = 'Internal Area', 'Internal Area'

    class ValidationSeverity(models.TextChoices):
        ERROR = 'Error', 'Error'
        WARNING = 'Warning', 'Warning'
    
    # --- Core fields (exact names you want) ---
    location_type_code = models.CharField(
        max_length=50,
        unique=True,
        db_index=True
    )
    
    location_type_name = models.CharField(
        max_length=100,
        db_index=True
    )
    
    category = models.CharField(
        max_length=50,
        choices=Category.choices,
        default=Category.INTERNAL_AREA
    )  # This maps to 'location_type' in the API
    
    description = models.TextField(blank=True, null=True)
    
    # --- Boolean flags ---
    requires_legal_entity = models.BooleanField(default=False)
    requires_responsible_branch = models.BooleanField(default=False)
    requires_department = models.BooleanField(default=False)
    requires_custodian = models.BooleanField(default=False)
    requires_address = models.BooleanField(default=False)
    requires_gps = models.BooleanField(default=False)
    external_location_allowed = models.BooleanField(default=False)
    default_internal_location = models.BooleanField(default=False)
    
    # --- The three fields renamed from is_ to default_ ---
    default_asset = models.BooleanField(default=False)       # was: is_asset_assignable
    default_inventory = models.BooleanField(default=False)   # was: is_inventory_storable
    default_critical = models.BooleanField(default=False)    # was: is_critical_infrastructure
    
    # --- Display / UI flags ---
    show_atm_fields = models.BooleanField(default=False)
    show_data_center_dr_fields = models.BooleanField(default=False)
    show_vault_cash_location_fields = models.BooleanField(default=False)
    show_project_site_fields = models.BooleanField(default=False)
    
    # --- Validation & Status ---
    validation_severity = models.CharField(
        max_length=20,
        choices=ValidationSeverity.choices,
        default=ValidationSeverity.ERROR
    )
    
    is_active = models.BooleanField(
        default=True,
        db_index=True
    )
    
    # --- Effective dates ---
    is_effective_from = models.DateTimeField(blank=True, null=True)
    is_effective_to = models.DateTimeField(blank=True, null=True)
    
    class Meta:
        db_table = 'org_locations'
        ordering = ['location_type_code']
        indexes = [
            models.Index(fields=['location_type_code', 'location_type_name']),
            models.Index(fields=['category', 'is_active']),
        ]
    
    def __str__(self):
        return f"{self.location_type_code} - {self.location_type_name}"