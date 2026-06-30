from django.db import models
from .base import BaseModel

class Country(BaseModel):
    country_code = models.CharField(max_length=3, unique=True)
    country_name = models.CharField(max_length=100)
    country_short_code = models.CharField(max_length=3, blank=True, null=True)
    is_effective_from = models.DateTimeField(blank=True, null=True)
    is_effective_to = models.DateTimeField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'org_countries'
        ordering = ['country_code']
    
    def __str__(self):
        return f"{self.country_code} - {self.country_name}"