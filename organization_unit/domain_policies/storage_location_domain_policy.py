# storage_location_domain_policy.py

from organization_unit.common.exceptions.exceptions import BusinessValidationError


class StorageLocationPolicy:
    
    def validate_create(self, data):
        if not data.get('storage_location_code'):
            raise BusinessValidationError("Storage location code is required.")
        if not data.get('storage_location_name'):
            raise BusinessValidationError("Storage location name is required.")
        if not data.get('warehouse'):
            raise BusinessValidationError("Warehouse is required.")
        return True
    
    def validate_update(self, data):
        if data.get('storage_location_code') and len(data.get('storage_location_code')) > 50:
            raise BusinessValidationError("Storage location code cannot exceed 50 characters.")
        return True
    
    