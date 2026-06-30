

from django.db import models
from .base import BaseModel
from .warehouse import Warehouse


class StorageLocation(BaseModel):
    storage_location_code = models.CharField(max_length=50)
    storage_location_name = models.CharField(max_length=100)
    storage_location_type = models.CharField(max_length=20, choices=[('ZONE', 'ZONE'), ('RACK', 'RACK'), ('SHELF', 'SHELF')])

    parent_storage_location = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True)
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE)
    is_pickable = models.BooleanField(default=True)
    is_locked = models.BooleanField(default=False)
    is_effective_from = models.DateTimeField(blank=True, null=True)
    is_effective_to = models.DateTimeField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'storage_locations'

        
        verbose_name = 'Storage Location'
        verbose_name_plural = 'Storage Locations'
        ordering = ['storage_location_name']
        indexes = [
            models.Index(fields=['storage_location_code', 'storage_location_name']),
            models.Index(fields=['storage_location_type', 'is_active']),
            models.Index(fields=['parent_storage_location', 'warehouse']),
        ]
        unique_together = [
            ['storage_location_code', 'warehouse'],
        ]
    
    def __str__(self):
        return f"{self.storage_location_code} - {self.storage_location_name}"