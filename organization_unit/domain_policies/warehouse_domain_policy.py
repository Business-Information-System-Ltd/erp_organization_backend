# warehouse_domain_policy.py

from organization_unit.common.exceptions.exceptions import BusinessValidationError


class WarehousePolicy:
    
    def validate_create(self, data):
        if not data.get('warehouse_code'):
            raise BusinessValidationError("Warehouse code is required.")
        if not data.get('warehouse_name'):
            raise BusinessValidationError("Warehouse name is required.")
        if not data.get('legal_entity'):
            raise BusinessValidationError("Legal entity is required.")
        return True
    
    def validate_update(self, data):
        if data.get('warehouse_code') and len(data.get('warehouse_code')) > 50:
            raise BusinessValidationError("Warehouse code cannot exceed 50 characters.")
        return True
    
    