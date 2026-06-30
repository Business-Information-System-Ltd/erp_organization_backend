
# from django.db import models
# from .base import BaseModel
# from organization_unit.constants.constants import SBUType

# class SBU(BaseModel):
#     sbu_code = models.CharField(max_length=50, unique=True)
#     sbu_name = models.CharField(max_length=100)
#     sbu_type = models.CharField(max_length=50, choices=SBUType.choices)  
#     manager = models.CharField(max_length=100)
#     product_line_code = models.CharField(max_length=50, default='DIGITAL_PRODUCTS')
#     service_line_code = models.CharField(max_length=50, default='DIGITAL_SERVICES')
#     class Meta:
#         db_table = "org_sbus"

#     def __str__(self):
#         return self.sbu_name
from django.db import models
from .base import BaseModel

class SBU(BaseModel):
    sbu_code = models.CharField(max_length=50, unique=True)
    sbu_name = models.CharField(max_length=100)
    sbu_type = models.CharField(max_length=50)
    manager = models.CharField(max_length=100)
    product_line_code = models.CharField(max_length=50, default='DIGITAL_PRODUCTS')
    service_line_code = models.CharField(max_length=50, default='DIGITAL_SERVICES')
    is_effective_from = models.DateTimeField(blank=True, null=True)
    is_effective_to = models.DateTimeField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'org_sbus'
    
    def __str__(self):
        return self.sbu_name