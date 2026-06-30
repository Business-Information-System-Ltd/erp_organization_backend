from django.db import models
from .base import BaseModel
from .legal_entity_profile import LegalEntityProfile
from .branch import Branch
from .cost_center import CostCenter
from .profit_center import ProfitCenter
from datetime import datetime


class Department(BaseModel):
    """
    Department model for managing departments
    """
    
    class DepartmentFunction(models.TextChoices):
        FUNCTION_1 = 'Function 1', 'Function 1'
        FUNCTION_2 = 'Function 2', 'Function 2'
    
    class Flag(models.TextChoices):
        FLAG_1 = 'Flag 1', 'Flag 1'
        FLAG_2 = 'Flag 2', 'Flag 2'
    
    # Basic Information
    dept_code = models.CharField(
        max_length=50,
        unique=True,
        db_index=True
    )
    dept_name = models.CharField(
        max_length=100,
        db_index=True
    )
    
    # Legal Entity
    legal_entity = models.ForeignKey(
        LegalEntityProfile,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='department_list',
        db_index=True
    )
    
    # Branch
    branch = models.ForeignKey(
        'Branch',
        on_delete=models.CASCADE,
        related_name='department_list'
    )
    
    # Parent Department
    parent_department = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='sub_departments',
        db_index=True
    )
    
    # Department Head
    dept_head = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )
    
    # Default Centers
    default_cost_center = models.ForeignKey(
        CostCenter,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='department_list',
        db_index=True
    )
    default_profit_center = models.ForeignKey(
        ProfitCenter,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='department_list',
        db_index=True
    )
    
    # Department Function
    dept_function = models.CharField(
        max_length=50,
        choices=DepartmentFunction.choices,
        default=DepartmentFunction.FUNCTION_1,
        db_index=True
    )
    
    # Flags
    flags = models.CharField(
        max_length=20,
        choices=Flag.choices,
        blank=True,
        null=True
    )
    
    # Status
    is_active = models.BooleanField(
        default=True,
        db_index=True
    )
    
    # Effective Date Range
    effective_from = models.DateField(
        null=True,
        blank=True
    )
    effective_to = models.DateField(
        null=True,
        blank=True
    )
    
    is_effective_from = models.DateTimeField(
        blank=True,
        null=True
    )
    is_effective_to = models.DateTimeField(
        blank=True,
        null=True
    )
    
    class Meta:
        db_table = 'org_departments'
        
        ordering = ['dept_name']
        indexes = [
            models.Index(fields=['dept_code', 'dept_name']),
            models.Index(fields=['legal_entity', 'branch']),
            models.Index(fields=['branch', 'is_active']),
            models.Index(fields=['parent_department', 'is_active']),
            models.Index(fields=['dept_function', 'is_active']),
            models.Index(fields=['effective_from', 'effective_to']),
        ]
        unique_together = [
            ['dept_code', 'legal_entity'],
            ['dept_code', 'branch'],
        ]
    
    def __str__(self):
        return f"{self.dept_code} - {self.dept_name}"
    
   
   